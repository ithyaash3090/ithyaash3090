<!-- SKY:START -->
<div align="center">
  <img alt="8-bit Pixel Sky Timeline — Morning to Night (IST)" src="https://raw.githubusercontent.com/ithyaash3090/ithyaash3090/main/assets/pixel-sky.svg?v=1798298310" width="100%" />
</div>
<!-- SKY:END -->

---

### `whoami`

```console
$ whoami --full
user        : Ithyaash S (ithyaash3090)
education   : B.Tech CCE @ Amrita Vishwa Vidyapeetham, Coimbatore
building    : offline biometrics, ICU clinical ML & web engineering
open_source : Intel IoT Club (AI Wing) member · active PR reviewer · MIT-licensed tools
interests   : edge/CPU inference, LLMs, systems programming & hackathons
motto       : ship real local-first software, not notebook-only demos
```

I build local-first AI systems designed to run reliably on everyday hardware—from Windows 11 lock-screen voice authentication (`v3.0.1`) and offline passport forensics to clinical deterioration forecasting on MIMIC-IV. Beyond solo builds, I actively collaborate as a member in [Intel IoT Club](https://github.com/Intel-IoT-Club-2026-2027/intel-iot-club-website) (AI Wing), review team PRs, and ship prototypes at AI/ML hackathons.

<!-- SPOTLIGHT:START -->
> $\color{#38bdf8}\textsf{\textbf{★ FEATURED LIVE WEBSITE}}$ — **[VoiceAuth v3.0.1 Portal ↗](https://ithyaash3090.github.io/Voice-Authentication/)**
>
> Interactive product site with live lock-screen preview, dark/light toggle, Windows 11 x64 CPU installer (`VoiceAuth-Setup.exe`), and microphone calibration docs:
> <a href="https://ithyaash3090.github.io/Voice-Authentication/"><kbd>&nbsp;Open Live Website ↗&nbsp;</kbd></a>&nbsp;
> <a href="https://ithyaash3090.github.io/Voice-Authentication/guide.html"><kbd>&nbsp;Mic &amp; Setup Guide ↗&nbsp;</kbd></a>&nbsp;
> <a href="https://github.com/ithyaash3090/Voice-Authentication/releases/latest"><kbd>&nbsp;Download v3.0.1 ↗&nbsp;</kbd></a>
<!-- SPOTLIGHT:END -->

---

### Interactive Project Tiles

Click any tile's drawer to expand its architecture, benchmarks, or endpoints inline. Edit [`projects.json`](./projects.json) anytime to add, remove, or reorder displayed repos.

<!-- PROJECTS:START -->
<table>
  <tr>
    <td width="50%" valign="top">
      $\color{#10b981}\textsf{\textbf{◆ 01 · BIOMETRICS}}$ &nbsp;·&nbsp; $\color{#10b981}\textsf{● v3.0.1 LIVE}$
      <br /><br />
      <a href="https://github.com/ithyaash3090/Voice-Authentication"><strong>Voice-Authentication</strong></a>
      &nbsp;
      <a href="https://ithyaash3090.github.io/Voice-Authentication/"><kbd>Website ↗</kbd></a>
      <br />
      Offline Windows 11 (<code>Win + L</code>) voice logon running entirely on local CPU.
      <br /><br />
      <details>
        <summary>Inspect pipeline &amp; modules</summary>
        <br />
        <ul>
          <li><strong>Wake / phrase:</strong> Offline Vosk passphrase spotting</li>
          <li><strong>Speaker ID:</strong> ECAPA-TDNN ONNX embeddings</li>
          <li><strong>Liveness:</strong> Spectral anti-spoofing validation</li>
          <li><strong>Stack:</strong> <code>Python</code> · <code>C#</code> · <code>C++</code> · <code>Inno Setup</code></li>
        </ul>
      </details>
    </td>
    <td width="50%" valign="top">
      $\color{#38bdf8}\textsf{\textbf{◆ 02 · CLINICAL ML}}$ &nbsp;·&nbsp; $\color{#38bdf8}\textsf{● 0.9376 AUROC}$
      <br /><br />
      <a href="https://github.com/ithyaash3090/AI-Predictive-and-Adaptive-Ventilator-System-MIMIC-IV"><strong>MIMIC-IV Adaptive Ventilator</strong></a>
      &nbsp;
      <a href="https://github.com/ithyaash3090/AI-Predictive-and-Adaptive-Ventilator-System-MIMIC-IV"><kbd>Repo ↗</kbd></a>
      <br />
      ICU deterioration forecasting coupled with a bounded adaptive ventilation controller.
      <br /><br />
      <details>
        <summary>Inspect clinical benchmarks</summary>
        <br />
        <ul>
          <li><strong>Cohort:</strong> 10,099 hourly records across 139 ICU stays (100 patients)</li>
          <li><strong>Validation:</strong> Strict patient-grouped <code>GroupKFold (k=5)</code></li>
          <li><strong>XGBoost:</strong> <code>0.9376 ± 0.0227</code> AUROC · <code>96.47%</code> specificity</li>
          <li><strong>Lead time:</strong> <code>3.83h</code> average early warning</li>
        </ul>
      </details>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      $\color{#fbbf24}\textsf{\textbf{◆ 03 · VISION / OCR}}$ &nbsp;·&nbsp; $\color{#fbbf24}\textsf{● 5 STARS}$
      <br /><br />
      <a href="https://github.com/ithyaash3090/AI-Based-Fake-Identity-Detector-System"><strong>Fake Identity &amp; Passport Detector</strong></a>
      &nbsp;
      <a href="https://github.com/ithyaash3090/AI-Based-Fake-Identity-Detector-System"><kbd>Repo ↗</kbd></a>
      <br />
      Local passport MRZ &amp; national ID verification with tampering checks and ArcFace matching.
      <br /><br />
      <details>
        <summary>Inspect verification endpoints</summary>
        <br />
        <ul>
          <li><strong>MRZ API:</strong> <code>POST /api/v1/verify-mrz</code> (Tesseract + ICAO 9303 Mod-10)</li>
          <li><strong>Non-MRZ:</strong> <code>POST /api/v1/verify-non-mrz</code> (IDs, licenses, visas)</li>
          <li><strong>Forensics:</strong> Laplacian sharpness + Error Level Analysis (ELA)</li>
          <li><strong>Face match:</strong> DeepFace ArcFace 1:1 via <code>FastAPI</code> + <code>Streamlit</code></li>
        </ul>
      </details>
    </td>
    <td width="50%" valign="top">
      $\color{#a78bfa}\textsf{\textbf{◆ 04 · WEB / CLUB}}$ &nbsp;·&nbsp; $\color{#a78bfa}\textsf{● NEXT.JS 16}$
      <br /><br />
      <a href="https://github.com/Intel-IoT-Club-2026-2027/intel-iot-club-website"><strong>Intel IoT Club Website</strong></a>
      &nbsp;
      <a href="https://github.com/Intel-IoT-Club-2026-2027/intel-iot-club-website"><kbd>Repo ↗</kbd></a>
      <br />
      Amrita Intel IoT Club web platform engineered with E2E and accessibility gates.
      <br /><br />
      <details>
        <summary>Inspect frontend stack &amp; QA</summary>
        <br />
        <ul>
          <li><strong>Stack:</strong> Next.js 16 App Router, React 19, TypeScript 5, Tailwind v4</li>
          <li><strong>UI / Motion:</strong> Framer Motion, shadcn, Lucide</li>
          <li><strong>QA gates:</strong> Playwright E2E, <code>@axe-core/playwright</code> a11y, bundle budgets</li>
          <li><strong>Recent PRs:</strong> Team links, navigation, section order &amp; contact flow</li>
        </ul>
      </details>
    </td>
  </tr>
</table>
<!-- PROJECTS:END -->

---

### Currently Working On

<!-- WORKING:START -->
| Repository | Focus | Stack | Last Active |
| :--- | :--- | :--- | :--- |
| [`TaskDive-AI-Agent-Hackathon-2026`](https://github.com/ithyaash3090/TaskDive-AI-Agent-Hackathon-2026) | TaskDive — Zero-egress, hybrid UIA + local VLM autonomous desktop agent with tokenized PII redaction, HITL safety gates, and interactive sandbox replay (AI Agent Hackathon 2026). | `Python` | `26 Dec 2026` |
| [`AI-Predictive-and-Adaptive-Ventilator-System-MIMIC-IV`](https://github.com/ithyaash3090/AI-Predictive-and-Adaptive-Ventilator-System-MIMIC-IV) | MIMIC-IV Clinical Deterioration Forecasting & Bounded Adaptive ICU Ventilator Controller | `Python` | `22 Dec 2026` |
| [`AI-Based-Fake-Identity-Detector-System`](https://github.com/ithyaash3090/AI-Based-Fake-Identity-Detector-System) | Offline Passport Verification & ArcFace Biometric Matching Engine | `Python` | `18 Dec 2026` |
<!-- WORKING:END -->

---

### Tech Stack

| Domain | Tools &amp; Frameworks |
| :--- | :--- |
| $\color{#10b981}\textsf{\textbf{◆ BIOMETRICS / SPEECH}}$ | <kbd>Python</kbd> <kbd>ONNX Runtime</kbd> <kbd>ECAPA-TDNN</kbd> <kbd>Vosk</kbd> <kbd>Spectral Liveness</kbd> |
| $\color{#38bdf8}\textsf{\textbf{◆ CLINICAL ML}}$ | <kbd>XGBoost</kbd> <kbd>LightGBM</kbd> <kbd>scikit-learn</kbd> <kbd>MIMIC-IV</kbd> <kbd>GroupKFold</kbd> |
| $\color{#fbbf24}\textsf{\textbf{◆ VISION / OCR}}$ | <kbd>OpenCV</kbd> <kbd>DeepFace ArcFace</kbd> <kbd>Tesseract OCR</kbd> <kbd>ELA Forensics</kbd> |
| $\color{#a78bfa}\textsf{\textbf{◆ SYSTEMS / DESKTOP}}$ | <kbd>C++</kbd> <kbd>C#</kbd> <kbd>Win32 CredProv</kbd> <kbd>Inno Setup</kbd> |
| $\color{#f472b6}\textsf{\textbf{◆ WEB / APIS / QA}}$ | <kbd>TypeScript</kbd> <kbd>Next.js 16</kbd> <kbd>React 19</kbd> <kbd>Tailwind v4</kbd> <kbd>FastAPI</kbd> <kbd>Streamlit</kbd> <kbd>Playwright</kbd> |

---

### Contributions &amp; Code Footprint

<!-- STATS:START -->
> $\color{#34d399}\textsf{\textbf{★ 12-MONTH HIGHLIGHTS}}$ — **`1,062` contributions** · **`550` commits** · **`137` pull requests** · **`49` PR reviews** · **`260` issues** · **`16` stars**

<details open>
<summary><strong>Contribution Details by Repository</strong> — commits, PRs &amp; code reviews</summary>

| Repository | Commits | Pull Requests | PR Reviews | Role / Area |
| :--- | :---: | :---: | :---: | :--- |
| [`Voice-Authentication`](https://github.com/ithyaash3090/Voice-Authentication) | `223` | `65` | `6` | Windows 11 offline voice logon (v3.0.1 release & docs) |
| [`AI-Predictive-and-Adaptive-Ventilator-System-MIMIC-IV`](https://github.com/ithyaash3090/AI-Predictive-and-Adaptive-Ventilator-System-MIMIC-IV) | `192` | `29` | `35` | MIMIC-IV ICU deterioration ML & adaptive controller |
| [`Intel-IoT-Club-2026-2027/intel-iot-club-website`](https://github.com/Intel-IoT-Club-2026-2027/intel-iot-club-website) | `51` | `16` | `0` | Next.js 16 club platform, navigation & accessibility QA |
| [`TaskDive-AI-Agent-Hackathon-2026`](https://github.com/ithyaash3090/TaskDive-AI-Agent-Hackathon-2026) | `23` | `20` | `0` | ML / hackathon collaboration |
| [`AI-Based-Fake-Identity-Detector-System`](https://github.com/ithyaash3090/AI-Based-Fake-Identity-Detector-System) | `35` | `5` | `8` | Offline passport MRZ OCR, ELA forensics & ArcFace matching |

</details>

<div align="center">
  <img alt="Code Footprint — Language Breakdown" src="https://raw.githubusercontent.com/ithyaash3090/ithyaash3090/main/assets/lang-bar.svg?v=1798298310" width="100%" />
</div>
<!-- STATS:END -->

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/ithyaash3090/ithyaash3090/output/github-contribution-grid-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/ithyaash3090/ithyaash3090/output/github-contribution-grid-snake.svg" />
    <img alt="Animated GitHub Contribution Snake" src="https://raw.githubusercontent.com/ithyaash3090/ithyaash3090/output/github-contribution-grid-snake-dark.svg" width="100%" />
  </picture>
</div>

---

### Let's Connect

<a href="https://ithyaash3090.github.io/Voice-Authentication/"><kbd>&nbsp;VoiceAuth Website ↗&nbsp;</kbd></a>
&nbsp;
<a href="https://www.linkedin.com/in/ithyaash-s-1aaa49377"><kbd>&nbsp;LinkedIn ↗&nbsp;</kbd></a>
&nbsp;
<a href="mailto:ithyaash3090@gmail.com"><kbd>&nbsp;Email ↗&nbsp;</kbd></a>
&nbsp;
<a href="https://github.com/ithyaash3090?tab=repositories"><kbd>&nbsp;All Repositories ↗&nbsp;</kbd></a>
