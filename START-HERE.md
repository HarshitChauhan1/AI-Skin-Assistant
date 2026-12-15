# SkinBrief · Add a working demo to your GitHub fork

This package adds a launcher and a visit-note prototype to [AI with Hassan’s AI Skin Specialist](https://github.com/AIwithhassan/ai-skin-specialist). The original source and sample media stay in the upstream repository. The add-on does not include those files.

## 1. Sabse pehle bina key ke try karo

ZIP extract karo. `docs/index.html` ko Chrome mein kholo. **Hinglish** choose karo. Example mein time ko “5 din” se “7 din” karo. **Create visit note** dabao. Time field mein “7 din se” aana chahiye. Field correct karke **Save TXT** try karo.

Ye public demo JavaScript rules use karta hai. Simple examples miss ho sakte hain. Note review karo. Read aloud browser ki available voice use karta hai. Kuch voices online service use kar sakti hain.

## 2. GitHub par original project lo

1. [Create a fork](https://github.com/AIwithhassan/ai-skin-specialist/fork) kholo. Owner mein apna username select karke **Create fork** dabao. Original author ka credit rehne do.
2. Apne fork mein **Add file → Upload files** kholo. Extracted folder ke andar ke items drag karo. ZIP ya poora outer folder mat chadhaana. **Commit changes** karo.
3. Check karo ki `start.sh`, `skinbrief.py` aur `main.py` same level par hain. `docs` ke andar `index.html` hona chahiye.
4. Apne fork mein **Code → Codespaces → Create codespace on main** kholo. Terminal mein `bash start.sh --check` chalaao. Ye sirf required files check karta hai.

## 3. Original chatbot chalao

[Groq](https://console.groq.com/keys) aur [Deepgram](https://console.deepgram.com/) mein API keys banao. Apne account ki free limits aur credits check kar lo. MiniMax aur ElevenLabs keys default route mein use nahi hoti.

Personal Ubuntu/Debian Codespace ke terminal mein run karo.

```bash
bash start.sh
```

- Script review kar lo. Ye zarurat padne par FFmpeg, PortAudio, build tools aur uv install karta hai, phir repository ki locked dependencies ko Python 3.11 ke saath set up karta hai.
- Hidden prompts par pehle Groq aur phir Deepgram key paste karke Enter dabao. Screen par key dikhai nahi degi. Script existing GROQ_API_KEY aur DEEPGRAM_API_KEY environment variables bhi read kar sakti hai. Chat, GitHub files, screenshots aur HTML mein keys kabhi mat daalo.
- **Ports → 7860 → Open in Browser** kholo. Visibility **Private** rakho. Agar port auto-detect nahi hota, Ports mein **Forward a Port** se 7860 add karo.
- Sample voice aur sample image upload karo. **Analyze Concern** dabao. Default Groq flow ko image chahiye. Video alone kaam nahi karega. Mic unavailable ho toh audio file upload karo.
- Launcher original Python files ki temporary copy run karta hai. Isse tracked sample audio overwrite nahi hota. Groq ka purana Scout model retire ho chuka hai. Launcher environment mein Qwen vision model set karta hai. Gradio aur hosting environment temporary media store kar sakte hain.
- Original app audio aur image/text Groq ko bhejta hai. Response ka text Deepgram ko jaata hai. Sirf fictional, non-identifying samples test karo. Ye educational project hai. Isse diagnosis ya treatment decide mat karo.
- Band karne ke liye Ctrl+C dabao. Kaam khatam hone par [Codespaces](https://github.com/codespaces) se codespace stop karo. Compute aur storage ki monthly limits hoti hain.

## 4. Agar sirf Groq key hai

Original server pehle Ctrl+C se band karo. Is command se alag SkinBrief app chalega. Iske liye Python 3.11+ chahiye. Koi pip package zaroori nahi.

```bash
python3 skinbrief.py
```

Hidden prompt par Groq key do. Private port 7860 kholo. Pehle sample text se note banao. Optional audio clip ko Whisper se transcribe karo, text review karo, phir note banao. Optional image sirf lighting aur focus estimate ke liye hai. Browser voice se note sun sakte ho. Original chatbot aur SkinBrief ke beech data automatically transfer nahi hota. Fictional transcript manually paste kar sakte ho.

- Text limit 1,200 characters hai. Audio MP3, WAV, WebM, M4A ya OGG ho aur 5 MB tak ho. PNG, JPEG aur WebP images 6 MB tak ho sakti hain.
- Transcribe dabane par audio Groq ko jaata hai. Note banate waqt text aur optional resized image Groq ko jaate hain. Public Pages demo mein API upload controls nahi hain.
- Python server sirf private development ke liye hai. Isme user accounts aur production rate controls nahi hain. Port ko public mat karo.
- HTTP 401 par key check karo. HTTP 429 par quota reset ka wait karo. Model unavailable ho toh [Groq vision docs](https://console.groq.com/docs/vision) check karo. Dono launchers mein SKINBRIEF_MODEL se compatible model set kar sakte ho. SkinBrief ko JSON mode aur reasoning_effort support chahiye.

## 5. Recruiter ke liye public demo

Apne fork mein **Settings → Pages → Deploy from a branch → main → /docs → Save** select karo. Deployment complete hone ke baad Pages ka **Visit site** link incognito window mein check karo. Sirf /docs ka demo publish hoga. Pages Python server run nahi karta.

Repository ke **About** mein website link daalo. **Your profile → Customize your pins** mein repo select karke **Save pins** karo. README ke top par apna verified link aur apne changes ka short explanation add karo. Original attribution rakho.

### Suggested README introduction

> SkinBrief is an educational extension of AI with Hassan’s AI Skin Specialist. The public demo turns English and Hinglish examples into editable visit notes using browser rules. The separate private Python app supports Groq Whisper transcription, phrase extraction and an optional photo readability check. It uses fictional examples only.

### Interview ke liye apna change

1. Public demo mein “Meri hatheli par 2 din se ek patch hai” try karo. Body area blank rahega.
2. `test_notes.cjs` ke cases mein expected values ke saath ye test daalo. Run karke failure dekho.

```js
['Meri hatheli par 2 din se ek patch hai', 'hatheli', '2 din se', ''],
```

3. `docs/index.html` mein location pattern ke andar `haath|hath` ko `haath|hatheli|hath` se replace karo. Phir tests rerun karo. Apne change ka separate commit banao.
4. Interview mein show karo ki pattern kya miss kar raha tha, kaise test likha aur output kaise verify kiya. Apna actual contribution hi résumé mein likho. Model training, medical accuracy ya video understanding ka claim mat karo.

## Developer checks

```bash
python3 -m unittest -v test_skinbrief.py
node test_notes.cjs
bash -n start.sh
```

Tests use fictional text, simulated API responses and an ephemeral local server. They do not measure medical performance. The upstream Gradio app and external services require a separate live check. The package includes no real keys, patient records or pre-trained model weights.

## References

- [Original tutorial](https://www.youtube.com/watch?v=oPkM34QDupc) and [repository](https://github.com/AIwithhassan/ai-skin-specialist)
- [Groq model retirements](https://console.groq.com/docs/deprecations), [free limits](https://console.groq.com/docs/rate-limits) and [Whisper](https://console.groq.com/docs/speech-to-text)
- [Deepgram pricing](https://deepgram.com/pricing)
- [Codespaces](https://docs.github.com/en/codespaces/developing-in-a-codespace/creating-a-codespace-for-a-repository) and [GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)
