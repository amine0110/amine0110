<p align="center">
  <a href="https://pycad.co"><img src="assets/banner.svg" alt="Mohammed El Amine Mokhtari, co-founder and tech lead at PYCAD. Medical imaging software: DICOM viewers, AI segmentation, implant planning and open CT models." width="100%"></a>
</p>

<p align="center">
  <a href="https://pycad.co"><img src="https://img.shields.io/badge/pycad.co-FFC60A?style=for-the-badge&logo=googlechrome&logoColor=black" alt="pycad.co"></a>
  <a href="https://github.com/pycadd"><img src="https://img.shields.io/badge/pycadd-161b22?style=for-the-badge&logo=github&logoColor=white" alt="PYCAD on GitHub"></a>
  <a href="https://huggingface.co/amine0110/fennecseg"><img src="https://img.shields.io/badge/Models-161b22?style=for-the-badge&logo=huggingface&logoColor=FFC60A" alt="Models on Hugging Face"></a>
  <a href="https://www.youtube.com/channel/UCdYyILlPlehK4fKS5DiuMXQ"><img src="https://img.shields.io/badge/YouTube-161b22?style=for-the-badge&logo=youtube&logoColor=FF0000" alt="PYCAD on YouTube"></a>
  <a href="https://www.linkedin.com/in/mohammed-el-amine-mokhtari/"><img src="https://img.shields.io/badge/LinkedIn-161b22?style=for-the-badge&logo=linkedin&logoColor=0A66C2" alt="LinkedIn"></a>
</p>

## Right now: FennecSeg

<a href="https://github.com/pycadd/FennecSeg"><img src="assets/turntable.gif" alt="Rotating 3D view of all nine FennecSeg models' predictions on one whole-body CT" width="270" align="right"></a>

Our open CT segmentation models. One whole-body scan goes in, 145 labelled structures come out, and each model takes about a second on a desktop GPU.

- 🧩 **Nine free models**: organs, vessels, spine, ribs, bones, muscles and limbs. Apache-2.0.
- ⚡ **Small and fast**: accuracy close to TotalSegmentator on its own test split, with compact networks.
- 🔬 **Inside 3D Slicer**: the same models as an extension, [SlicerFennecSeg](https://github.com/pycadd/SlicerFennecSeg).
- 📏 **FennecLens**: age, sex, height and weight estimated from the segmentations. Research use.

[**Code**](https://github.com/pycadd/FennecSeg) · [**Project page**](https://pycadd.github.io/FennecSeg/) · [**Models**](https://huggingface.co/amine0110/fennecseg) · [**FennecSeg paper**](https://arxiv.org/abs/2611.38223) · [**FennecLens paper**](https://arxiv.org/abs/2612.31303)

<br clear="right">

<p align="center">
  <a href="https://arxiv.org/abs/2612.31303"><img src="assets/fenneclens.jpg" alt="FennecLens 0.3 on 1,991 adult PET/CT scans: estimated against real age, weight and height, and 99% of sexes correctly estimated" width="100%"></a>
</p>

## What we build at PYCAD

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://pycad.co/products/"><img src="assets/card-dicom-viewer.jpg" alt="PYCAD DICOM Viewer showing a 3D segmentation of ribs, spine and organs" width="100%"></a>
      <b><a href="https://pycad.co/products/">DICOM Viewer</a></b><br>
      CT and MRI in the browser, with AI segmentation and 3D. Nothing to install.
    </td>
    <td width="50%" valign="top">
      <a href="https://pycad.co/products/dental-viewer/"><img src="assets/card-dental-viewer.jpg" alt="PYCAD Dental Viewer with a panoramic view, the mandibular canal and an implant in 3D" width="100%"></a>
      <b><a href="https://pycad.co/products/dental-viewer/">Dental Viewer</a></b><br>
      CBCT to panoramic, mandibular canal tracing and implant planning.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://pycad.co/demos/"><img src="assets/card-implant-demo.jpg" alt="Interactive 3D demo of a reverse shoulder baseplate" width="100%"></a>
      <b><a href="https://pycad.co/demos/">Interactive 3D implant demos</a></b><br>
      Step-by-step 3D walk-throughs of an implant, in the browser.
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/pycadd/SlicerFennecSeg"><img src="assets/card-slicer.jpg" alt="FennecSeg segmentations shown in 3D Slicer" width="100%"></a>
      <b><a href="https://github.com/pycadd/SlicerFennecSeg">FennecSeg in 3D Slicer</a></b><br>
      Our open models, one click away in the tool researchers already use.
    </td>
  </tr>
</table>

We also build complete platforms for clients in dentistry, orthopedics and forensic medicine: viewer, case management, segmentation and PACS in one product. [See the case studies](https://pycad.co/case-studies/).

## Live from PYCAD

### Latest commits

<!-- commits:start -->
| Date | Repository | Change |
|---|---|---|
| 21&nbsp;Dec&nbsp;2026 | [FennecSeg](https://github.com/pycadd/FennecSeg) | [FennecLens paper: arXiv 2612.31303 in README, citation and site](https://github.com/pycadd/FennecSeg/commit/d3c768e0c668255ffd679d6c375ed9cdc76c8a03) |
| 19&nbsp;Dec&nbsp;2026 | [FennecSeg](https://github.com/pycadd/FennecSeg) | [Site: dental CBCT model section (on request)](https://github.com/pycadd/FennecSeg/commit/03eff0694f74226beb1604b1bf8517e392f2ccdf) |
| 19&nbsp;Dec&nbsp;2026 | [FennecSeg](https://github.com/pycadd/FennecSeg) | [README: dental model pictures](https://github.com/pycadd/FennecSeg/commit/150c6e78a369e0061daabcc152976c995f091e4b) |
| 19&nbsp;Dec&nbsp;2026 | [FennecSeg](https://github.com/pycadd/FennecSeg) | [README: dental CBCT model, available on request](https://github.com/pycadd/FennecSeg/commit/05468f95967934d9dfc7753c508964acc50c93e9) |
| 18&nbsp;Dec&nbsp;2026 | [FennecSeg](https://github.com/pycadd/FennecSeg) | [README: link to the project page](https://github.com/pycadd/FennecSeg/commit/66b400ed0b3ed8955ef53de2381489f349113536) |
| 18&nbsp;Dec&nbsp;2026 | [SlicerFennecSeg](https://github.com/pycadd/SlicerFennecSeg) | [fennecseg library 0.4.0 (limbs28 from the main model repo, GPU memory fix, FennecLens 0.3)](https://github.com/pycadd/SlicerFennecSeg/commit/63ea7e85ff694d6a49f06f385ebcc6f56b781cdd) |
<!-- commits:end -->

### Latest videos

<!-- videos:start -->
<table>
  <tr>
    <td width="33%" valign="top">
      <a href="https://www.youtube.com/watch?v=iurVKrzdOXs"><img src="https://i.ytimg.com/vi/iurVKrzdOXs/mqdefault.jpg" alt="" width="100%"></a><br>
      <a href="https://www.youtube.com/watch?v=iurVKrzdOXs">The 10% error hiding in your surgical planning meshes</a><br>
      <sub>23 Nov 2026</sub>
    </td>
    <td width="33%" valign="top">
      <a href="https://www.youtube.com/watch?v=5x45Y59_7ck"><img src="https://i.ytimg.com/vi/5x45Y59_7ck/mqdefault.jpg" alt="" width="100%"></a><br>
      <a href="https://www.youtube.com/watch?v=5x45Y59_7ck">Share a dental implant plan with one link (CBCT + surgical guide)</a><br>
      <sub>5 Nov 2026</sub>
    </td>
    <td width="33%" valign="top">
      <a href="https://www.youtube.com/watch?v=2APJcqEbNuI"><img src="https://i.ytimg.com/vi/2APJcqEbNuI/mqdefault.jpg" alt="" width="100%"></a><br>
      <a href="https://www.youtube.com/watch?v=2APJcqEbNuI">Is the implant too close to the nerve? Measure it</a><br>
      <sub>9 Oct 2026</sub>
    </td>
  </tr>
</table>
<!-- videos:end -->

More on the [PYCAD YouTube channel](https://www.youtube.com/channel/UCdYyILlPlehK4fKS5DiuMXQ).

### Latest posts

<!-- posts:start -->
- [Streak2Inverse: per-scan denoising for dark-field lung CT](https://pycad.co/blog/streak2inverse-zero-shot-dark-field-ct-denoising/) · 21 Dec 2026
- [Palette Augmentation: keep the texture inside the lesion](https://pycad.co/blog/palette-augmentation-texture-medical-segmentation/) · 21 Dec 2026
- [Few-Shot Retrieval for MRI Sequence Checks, No Retraining](https://pycad.co/blog/mri-quality-check-few-shot-retrieval-sequence-detection/) · 20 Dec 2026
- [Frozen mammography models: check feature distance before you deploy](https://pycad.co/blog/mammography-foundation-models-cross-population-transfer/) · 20 Dec 2026
- [FennecSeg dental39: 39 Dental CBCT Structures in One Pass](https://pycad.co/blog/fennecseg-dental39-dental-cbct-segmentation-one-pass/) · 19 Dec 2026
<!-- posts:end -->

More on the [PYCAD blog](https://pycad.co/blog/).

<!-- stamp:start -->
<sub>These three lists refresh on their own every few hours. Last change: 21 Dec 2026.</sub>
<!-- stamp:end -->

## Open-source tutorials and tools

Older repositories that people still use to learn medical imaging with Python.

| Repository | What it is | Stars |
|---|---|---|
| [Liver-Segmentation-Using-Monai-and-PyTorch](https://github.com/amine0110/Liver-Segmentation-Using-Monai-and-PyTorch) | End-to-end 3D liver segmentation with MONAI | <img src="https://img.shields.io/github/stars/amine0110/Liver-Segmentation-Using-Monai-and-PyTorch?style=flat-square&label=&color=30363d" alt="stars"> |
| [SAM-Medical-Imaging](https://github.com/amine0110/SAM-Medical-Imaging) | Segment Anything applied to medical images | <img src="https://img.shields.io/github/stars/amine0110/SAM-Medical-Imaging?style=flat-square&label=&color=30363d" alt="stars"> |
| [nifti2dicom](https://github.com/amine0110/nifti2dicom) | Convert NIfTI volumes to DICOM series | <img src="https://img.shields.io/github/stars/amine0110/nifti2dicom?style=flat-square&label=&color=30363d" alt="stars"> |
| [pycad](https://github.com/amine0110/pycad) | Python helpers for medical imaging datasets and training | <img src="https://img.shields.io/github/stars/amine0110/pycad?style=flat-square&label=&color=30363d" alt="stars"> |
| [pycad-model-zoo](https://github.com/pycadd/pycad-model-zoo) | Trained nnU-Net segmentation models | <img src="https://img.shields.io/github/stars/pycadd/pycad-model-zoo?style=flat-square&label=&color=30363d" alt="stars"> |

## Research

I am also a PhD researcher at the ISIA Lab, University of Mons (UMONS), working on multimodal AI: how well language and vision models compare texts and review video content.

- [What Helps Language-Model Agents Review Violent Video?](https://arxiv.org/abs/2611.26776) A controlled comparison with a human evidence reference.
- [DisStance](https://amine0110.github.io/DisStance/), a dataset of similarity and relationship judgements between texts.

## Contact

For a project with PYCAD: [contact@pycad.co](mailto:contact@pycad.co) or [pycad.co/contact](https://pycad.co/contact/). Otherwise, [LinkedIn](https://www.linkedin.com/in/mohammed-el-amine-mokhtari/).
