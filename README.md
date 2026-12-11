```console
$ whoami --verbose
ithyaash3090  |  CCE @ Amrita Vishwa Vidyapeetham, Coimbatore
building      |  local-first AI, biometric auth, clinical ML & web tooling
```

<a href="https://www.linkedin.com/in/ithyaash-s-1aaa49377"><kbd>&nbsp;LinkedIn ↗&nbsp;</kbd></a>
&nbsp;
<a href="mailto:ithyaash3090@gmail.com"><kbd>&nbsp;ithyaash3090@gmail.com&nbsp;</kbd></a>
&nbsp;
<a href="https://ithyaash3090.github.io/Voice-Authentication/"><kbd>&nbsp;VoiceAuth v3.0 Portal ↗&nbsp;</kbd></a>
&nbsp;
<a href="#activity--telemetry"><kbd>&nbsp;Live Telemetry ↓&nbsp;</kbd></a>

---

### Interactive Project Tiles

Click any tile's toggle to inspect architecture, benchmarks, and endpoints inline.

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/ithyaash3090/Voice-Authentication"><strong>01 · Voice-Authentication</strong></a>
      &nbsp;
      <a href="https://github.com/ithyaash3090/Voice-Authentication/releases/latest"><kbd>v3.0.0</kbd></a>
      &nbsp;
      <a href="https://ithyaash3090.github.io/Voice-Authentication/"><kbd>Portal ↗</kbd></a>
      <br /><br />
      Offline Windows 11 (<code>Win + L</code>) biometric logon on CPU with zero cloud calls.
      <br /><br />
      <details>
        <summary>Inspect pipeline &amp; architecture</summary>
        <br />
        <ul>
          <li><strong>Passphrase spotting:</strong> Offline Vosk speech recognition</li>
          <li><strong>Speaker verification:</strong> ECAPA-TDNN ONNX embeddings</li>
          <li><strong>Anti-spoofing:</strong> Spectral liveness validation</li>
          <li><strong>Stack:</strong> <code>Python</code> · <code>C#</code> · <code>C++</code> · <code>Inno Setup</code></li>
          <li><strong>Docs:</strong> <a href="https://ithyaash3090.github.io/Voice-Authentication/guide.html">Mic &amp; Install Guide</a> · <a href="https://ithyaash3090.github.io/Voice-Authentication/contribute.html">Contributor Portal</a></li>
        </ul>
      </details>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/ithyaash3090/AI-Predictive-and-Adaptive-Ventilator-System-MIMIC-IV"><strong>02 · MIMIC-IV Adaptive Ventilator</strong></a>
      &nbsp;
      <kbd>0.9376 AUROC</kbd>
      <br /><br />
      ICU clinical deterioration forecasting paired with a bounded adaptive ventilation controller.
      <br /><br />
      <details>
        <summary>Inspect benchmarks &amp; dataset</summary>
        <br />
        <ul>
          <li><strong>Cohort:</strong> 10,099 hourly grid records across 139 ICU stays (100 patients)</li>
          <li><strong>Validation:</strong> Strict patient-grouped <code>GroupKFold (k=5)</code></li>
          <li><strong>XGBoost:</strong> <code>0.9376 ± 0.0227</code> AUROC · <code>0.8214</code> AUPRC · <code>96.47%</code> specificity</li>
          <li><strong>Warning lead time:</strong> <code>3.83 hours</code> prior to deterioration onset</li>
          <li><strong>Stack:</strong> <code>Python</code> · <code>XGBoost</code> · <code>LightGBM</code> · <code>JavaScript</code></li>
        </ul>
      </details>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/ithyaash3090/AI-Based-Fake-Identity-Detector-System"><strong>03 · Fake Identity &amp; Passport Detector</strong></a>
      &nbsp;
      <kbd>FastAPI + ArcFace</kbd>
      <br /><br />
      Local passport MRZ &amp; national ID verification with tampering checks and 1:1 face matching.
      <br /><br />
      <details>
        <summary>Inspect verification pipeline &amp; endpoints</summary>
        <br />
        <ul>
          <li><strong>MRZ mode:</strong> <code>POST /api/v1/verify-mrz</code> (Tesseract OCR + ICAO 9303 Mod-10 check digits)</li>
          <li><strong>Non-MRZ mode:</strong> <code>POST /api/v1/verify-non-mrz</code> for IDs, licenses, visas</li>
          <li><strong>Forensics:</strong> Laplacian sharpness + Error Level Analysis (ELA)</li>
          <li><strong>Biometrics:</strong> DeepFace ArcFace cosine face comparison via Streamlit UI</li>
          <li><strong>Stack:</strong> <code>Python</code> · <code>FastAPI</code> · <code>Streamlit</code> · <code>OpenCV</code></li>
        </ul>
      </details>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/Intel-IoT-Club-2026-2027/intel-iot-club-website"><strong>04 · Intel IoT Club Website</strong></a>
      &nbsp;
      <kbd>Next.js 16</kbd>
      <br /><br />
      Official Amrita Intel IoT Club web platform built with performance and accessibility gates.
      <br /><br />
      <details>
        <summary>Inspect frontend stack &amp; QA</summary>
        <br />
        <ul>
          <li><strong>Framework:</strong> Next.js 16 App Router, React 19, TypeScript 5, Tailwind v4</li>
          <li><strong>Motion &amp; UI:</strong> Framer Motion, shadcn, Lucide icons</li>
          <li><strong>Verification:</strong> Playwright E2E, <code>@axe-core/playwright</code> a11y audits, bundle-budget checks</li>
          <li><strong>Recent PRs:</strong> Team links, section ordering, navigation &amp; contact flow</li>
        </ul>
      </details>
    </td>
  </tr>
</table>

<details>
  <summary><strong>Interactive System Map</strong> — pan &amp; zoom architecture overview</summary>
  <br />

```mermaid
flowchart LR
  subgraph Edge["Edge & Biometric Security"]
    VA["Voice-Authentication<br/>Vosk + ECAPA-TDNN ONNX"]
    ID["Fake Identity Detector<br/>ICAO 9303 + ELA + ArcFace"]
  end

  subgraph Clinical["Clinical Time-Series ML"]
    ICU["MIMIC-IV Ventilator<br/>XGBoost + Adaptive Control"]
  end

  subgraph Web["Web & Club Engineering"]
    IOT["Intel IoT Club Site<br/>Next.js 16 + Playwright"]
  end

  Core(("ithyaash3090<br/>Local-First AI & Systems")) --> Edge
  Core --> Clinical
  Core --> Web
```

</details>

---

### Activity & Telemetry

<!-- STATS:START -->
```text
contributions (12m) : 783   commits : 439   PRs : 95   reviews : 42   issues : 202   stars : 7

Python       ████████████████████░░░░   84.3%
C#           █░░░░░░░░░░░░░░░░░░░░░░░    5.6%
C++          █░░░░░░░░░░░░░░░░░░░░░░░    4.1%
JavaScript   █░░░░░░░░░░░░░░░░░░░░░░░    2.6%
HTML         ░░░░░░░░░░░░░░░░░░░░░░░░    1.7%
Other        ░░░░░░░░░░░░░░░░░░░░░░░░    1.7%
```
<!-- STATS:END -->

<details>
  <summary><strong>Contribution Snake</strong> — animated playback across the last year's graph</summary>
  <br />
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/ithyaash3090/ithyaash3090/output/github-contribution-grid-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/ithyaash3090/ithyaash3090/output/github-contribution-grid-snake.svg" />
    <img alt="GitHub Contribution Snake" src="https://raw.githubusercontent.com/ithyaash3090/ithyaash3090/output/github-contribution-grid-snake-dark.svg" width="100%" />
  </picture>
</details>
