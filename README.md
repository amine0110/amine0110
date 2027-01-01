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

<a href="https://github.com/pycadd/FennecSeg"><img src="assets/turntable.gif" alt="Rotating 3D view of all nine FennecSeg models' predictions on one whole-body CT" width="32%" align="right"></a>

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
| 31&nbsp;Dec&nbsp;2026 | [SlicerFennecSeg](https://github.com/pycadd/SlicerFennecSeg) | [fennecseg library 0.7.0: lung vessels, lung segments and liver veins; notes shown at the…](https://github.com/pycadd/SlicerFennecSeg/commit/b4c5bb64b6d6e1f7a148e24e192c5a9b4026185e) |
| 31&nbsp;Dec&nbsp;2026 | [FennecSeg](https://github.com/pycadd/FennecSeg) | [lungsegments18: the 18 segments of the lungs from lobes, vessels and airways; library 0.7…](https://github.com/pycadd/FennecSeg/commit/b3c08237b1ea805deccb1c12c49681cbab71babd) |
| 30&nbsp;Dec&nbsp;2026 | [FennecSeg](https://github.com/pycadd/FennecSeg) | [liverveins2: hepatic and portal veins on contrast CT; steady speed over many scans; libra…](https://github.com/pycadd/FennecSeg/commit/3b38257cacca80506af45e71f8af15e615adc0e4) |
| 29&nbsp;Dec&nbsp;2026 | [FennecSeg](https://github.com/pycadd/FennecSeg) | [Docs: how to use the graphics cores of a Mac (--device mps)](https://github.com/pycadd/FennecSeg/commit/ce39d18eefabdc7923ba58621dd3ef2f4b11e897) |
| 29&nbsp;Dec&nbsp;2026 | [FennecSeg](https://github.com/pycadd/FennecSeg) | [lungvessels4: lung arteries, veins and airways; organ-first step; library 0.5.0](https://github.com/pycadd/FennecSeg/commit/790a97fc9f910b8ae36a699473371ec14ffbba16) |
| 29&nbsp;Dec&nbsp;2026 | [FennecSeg](https://github.com/pycadd/FennecSeg) | [Process long scans in stretches along z when the class buffer does not fit on the GPU](https://github.com/pycadd/FennecSeg/commit/8d1808d952646628d6d82e3230dfc50984e8b1b8) |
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
- [SegScale: Turn a Typed Organ Name Into CT and MRI Viewer Contours](https://pycad.co/blog/segscale-text-prompt-medical-image-contours/) · 1 Jan 2027
- [W4: Generate Missing FLAIR and CT Series for Side-by-Side Review](https://pycad.co/blog/w4-synthetic-mri-ct-image-translation/) · 1 Jan 2027
- [FennecSeg lungsegments18: Add Lung Segments to CT Viewer Overlays](https://pycad.co/blog/fennecseg-lungsegments18-chest-ct-lung-segments/) · 31 Dec 2026
- [SlicerAgentKit: Correcting Text-Prompted Masks Inside 3D Slicer](https://pycad.co/blog/sliceragentkit-3d-segmentation-refinement-slicer/) · 31 Dec 2026
- [FennecSeg lungvessels4: Separate Lung Artery and Vein CT Overlays](https://pycad.co/blog/fennecseg-lungvessels4-lung-vessels-airways-ct/) · 30 Dec 2026
<!-- posts:end -->

More on the [PYCAD blog](https://pycad.co/blog/).

<!-- stamp:start -->
<sub>These three lists refresh on their own every few hours. Last change: 1 Jan 2027.</sub>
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
