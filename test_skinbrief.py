"""Run python3 -m unittest -v test_skinbrief.py. No external requests or keys."""
import json
import unittest
from unittest.mock import patch
from urllib.error import HTTPError
from urllib.request import Request, urlopen
import threading
import skinbrief as app


class Tests(unittest.TestCase):
    @staticmethod
    def fake_answer(data):
        return {"choices": [{"message": {"content": json.dumps(data)}}]}

    def test_copy_verbatim(self):
        with patch.object(app, "send", return_value=self.fake_answer({
            "duration": "5 din se", "change": "invented", "quality": "dark",
            "location": "haath", "other": "injected"
        })):
            result = app.extract("demo", "Mere haath par 5 din se ek patch hai")
        self.assertEqual(result, dict(location="haath", duration="5 din se",
                                      change="", quality="uncertain"))

    def test_prompt_and_photo(self):
        with patch.object(app, "send", return_value=self.fake_answer({"quality":"clear"})) as send:
            result = app.extract("demo", "Text", "data:image/jpeg;base64,/9j/2Q==")
        self.assertEqual(result["quality"],"clear")
        self.assertEqual(json.loads(send.call_args.args[2])["messages"][1]["content"][1]["type"], "image_url")

    def test_invalid_inputs_rejected_locally(self):
        with patch.object(app, "send") as send:
            for text, image in [(" ", ""), ("a" * 1201, ""), ("text", "https://example.org/"),
                                ("text","data:image/jpeg;base64,bm90IGEganBlZw==")]:
                with self.assertRaises(ValueError):
                    app.extract("demo", text, image)
            for data, ext in [(b"", "mp3"), (b"data", "exe"), (b"x"*(app.MAX_AUDIO+1), "wav")]:
                with self.assertRaises(ValueError):
                    app.transcribe("demo", data, ext)
            send.assert_not_called()

    def test_bad_model_json(self):
        with patch.object(app, "send", return_value=self.fake_answer(["test"])):
            with self.assertRaises(ValueError):
                app.extract("demo","example")

    def test_whisper_upload(self):
        with patch.object(app, "send", return_value={"text":" sample "}) as send:
            self.assertEqual(app.transcribe("demo", b"sampleaudio","mp3"),{"text":"sample"})
            args = send.call_args.args
            self.assertEqual(args[1],"audio/transcriptions")
            self.assertIn(b"whisper-large-v3-turbo",args[2])
            self.assertIn(b"sampleaudio",args[2])

    def test_web_server(self):
        with app.ThreadingHTTPServer(("127.0.0.1",0),app.Handler) as server:
            server.key = "placeholder-for-unit-test"
            thread = threading.Thread(target=server.serve_forever,daemon=True)
            thread.start()
            self.addCleanup(thread.join, 2)
            base = f"http://127.0.0.1:{server.server_port}/"
            try:
                with urlopen(base) as res:
                    html = res.read()
                    self.assertNotIn(server.key.encode(), html)
                    self.assertIn(app.TOKEN.encode(), html)
                for path in ["skinbrief.py",".env","docs/index.html"]:
                    with self.assertRaises(HTTPError) as err:
                        urlopen(base+path)
                    self.assertEqual(err.exception.code,404)
                with self.assertRaises(HTTPError) as err:
                    urlopen(base+"extract", b"{}")
                self.assertEqual(err.exception.code,403)
                req = Request(base+"extract", data=b'{"text":"3 days"}',headers={"X-Session":app.TOKEN})
                with patch.object(app,"send",return_value=self.fake_answer({"duration":"3 days"})):
                    with urlopen(req) as res:
                        self.assertEqual(json.load(res)["duration"], "3 days")
                with patch.object(app, "send",side_effect=HTTPError("test",429,"limited",{},None)):
                    with self.assertRaises(HTTPError) as err:
                        urlopen(req)
                    self.assertIn(b"limit",err.exception.read())
            finally:
                server.shutdown()


if __name__ == "__main__":
    unittest.main()
