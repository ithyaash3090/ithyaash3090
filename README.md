<div align="center">
  <img alt="8-bit Pixel Sky Timeline — Morning to Night (IST)" src="./assets/pixel-sky.svg" width="100%" />
</div>

---

### `whoami`

```console
$ whoami --full
user     : Ithyaash (ithyaash3090)
degree   : B.Tech CCE @ Amrita Vishwa Vidyapeetham, Coimbatore
building : offline biometrics, ICU clinical ML & web engineering
```

I build local-first AI software meant to run on real machines without cloud round-trips—from Windows 11 lock-screen voice authentication to ICU clinical forecasting on MIMIC-IV and offline document forensics.

> [!IMPORTANT]
> **Featured Live Website — [VoiceAuth v3.0.0 Portal ↗](https://ithyaash3090.github.io/Voice-Authentication/)**
>
> Interactive product site with live lock-screen preview, dark/light toggle, Windows 11 x64 CPU installer (`VoiceAuth-Setup.exe`), and microphone calibration docs:
> <a href="https://ithyaash3090.github.io/Voice-Authentication/"><kbd>&nbsp;Open Live Website ↗&nbsp;</kbd></a>&nbsp;
> <a href="https://ithyaash3090.github.io/Voice-Authentication/guide.html"><kbd>&nbsp;Mic &amp; Setup Guide ↗&nbsp;</kbd></a>&nbsp;
> <a href="https://github.com/ithyaash3090/Voice-Authentication/releases/latest"><kbd>&nbsp;Download v3.0.0 ↗&nbsp;</kbd></a>

---

### Interactive Project Tiles

Click any tile's drawer to expand its architecture, benchmarks, or endpoints inline. Edit [`projects.json`](./projects.json) anytime to add, remove, or reorder displayed repos.

<!-- PROJECTS:START -->
<table>
  <tr>
    <td width="50%" valign="top">
      $\color{#ffffff}\colorbox{#059669}{\textsf{\textbf{ 01 · BIOMETRICS }}}$ &nbsp; $\color{#10b981}\textsf{\textbf{● v3.0.0 LIVE}}$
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
      $\color{#ffffff}\colorbox{#0284c7}{\textsf{\textbf{ 02 · CLINICAL ML }}}$ &nbsp; $\color{#38bdf8}\textsf{\textbf{● 0.9376 AUROC}}$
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
      $\color{#ffffff}\colorbox{#d97706}{\textsf{\textbf{ 03 · VISION / OCR }}}$ &nbsp; $\color{#fbbf24}\textsf{\textbf{● 4 STARS}}$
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
      $\color{#ffffff}\colorbox{#7c3aed}{\textsf{\textbf{ 04 · WEB / CLUB }}}$ &nbsp; $\color{#a78bfa}\textsf{\textbf{● NEXT.JS 16}}$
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
| [`AI-Based-Fake-Identity-Detector-System`](https://github.com/ithyaash3090/AI-Based-Fake-Identity-Detector-System) | Offline Passport Verification & ArcFace Biometric Matching Engine | `Python` | `11 Dec 2026` |
| [`AI-Predictive-and-Adaptive-Ventilator-System-MIMIC-IV`](https://github.com/ithyaash3090/AI-Predictive-and-Adaptive-Ventilator-System-MIMIC-IV) | MIMIC-IV ICU deterioration ML & adaptive controller | `Python` | `11 Dec 2026` |
| [`Voice-Authentication`](https://github.com/ithyaash3090/Voice-Authentication) | Windows 11 offline voice logon (v3.0.0 release & docs) | `Python` | `11 Dec 2026` |
<!-- WORKING:END -->

---

### Contributions &amp; Code Footprint

<!-- STATS:START -->
> [!TIP]
> **12-Month Contribution Highlights:** **`786` total contributions** · **`442` commits** · **`95` pull requests** · **`42` PR reviews** · **`202` issues** · **`7` stars**

<details open>
<summary><strong>Contribution Details by Repository</strong> — commits, PRs &amp; code reviews</summary>

| Repository | Commits | Pull Requests | PR Reviews | Role / Area |
| :--- | :---: | :---: | :---: | :--- |
| [`Voice-Authentication`](https://github.com/ithyaash3090/Voice-Authentication) | `202` | `48` | `3` | Windows 11 offline voice logon (v3.0.0 release & docs) |
| [`AI-Predictive-and-Adaptive-Ventilator-System-MIMIC-IV`](https://github.com/ithyaash3090/AI-Predictive-and-Adaptive-Ventilator-System-MIMIC-IV) | `154` | `25` | `35` | MIMIC-IV ICU deterioration ML & adaptive controller |
| [`Intel-IoT-Club-2026-2027/intel-iot-club-website`](https://github.com/Intel-IoT-Club-2026-2027/intel-iot-club-website) | `51` | `16` | `0` | Next.js 16 club platform, navigation & accessibility QA |
| [`AI-Based-Fake-Identity-Detector-System`](https://github.com/ithyaash3090/AI-Based-Fake-Identity-Detector-System) | `22` | `4` | `4` | Offline passport MRZ OCR, ELA forensics & ArcFace matching |
| [`ML-HACK`](https://github.com/pranavprasad25/ML-HACK) | `4` | `1` | `0` | ML / hackathon collaboration |

</details>

```text
Python       ████████████████████░░░░   84.4%
C#           █░░░░░░░░░░░░░░░░░░░░░░░    5.6%
C++          █░░░░░░░░░░░░░░░░░░░░░░░    4.1%
JavaScript   █░░░░░░░░░░░░░░░░░░░░░░░    2.5%
HTML         ░░░░░░░░░░░░░░░░░░░░░░░░    1.7%
Other        ░░░░░░░░░░░░░░░░░░░░░░░░    1.7%
```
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
<a href="mailto:ithyaash3090@gmail.com"><kbd>&nbsp;ithyaash3090@gmail.com&nbsp;</kbd></a>
&nbsp;
<a href="https://github.com/ithyaash3090?tab=repositories"><kbd>&nbsp;All Repositories ↗&nbsp;</kbd></a>
