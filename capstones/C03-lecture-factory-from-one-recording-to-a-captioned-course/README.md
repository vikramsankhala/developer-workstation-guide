# Capstone 3: Lecture factory: from one recording to a captioned course

Teaching case MGS-C03. The client and figures are fictional.

**Client:** A fictional skilling trust, Konkan Skills Mission  
**Effort estimate:** 5 weeks, trainer plus editor  
**Laboratories:** Audio (06), Video (07), Graphics (08), Animation (09), Multimedia automation (11), Training (13)

Thirty hours of classroom recording must become 90 short lessons with captions in English, clear sound and a tracked quiz each, watchable on a basic phone.

## 1. Frame

- Loudness within 1 LU of the target
- Captions reviewed by a person
- Each lesson under 25 MB
- No release without signed consent and approval

## 2. Design

```text
Raw recording  ->  Clean and level  ->  Cut and caption  ->  Quiz package  ->  Approve and publish
(operate, measure and feed corrections back)
```

| Decision | Choice and reason |
|---|---|
| Cutting | A human-edited cut list in CSV; machines only propose |
| Captions | Sidecar WebVTT, never burned in |
| Release | A manifest with hashes; only manifest files are published |

## 3. Build

Tested core: [`lesson_manifest.py`](lesson_manifest.py). It uses synthetic data.

```text
L03 held
released ['L01', 'L02']
```

## 4. Test and accept

- Automated: duration, size, loudness and caption overlap for every lesson
- Human: a reviewer watches every first lesson per speaker and a 10 percent sample
- Device: play on the cheapest target phone over a throttled connection

## 5. Deploy

### Free and free-tier route

- Publish static pages with the video files to the client's own web server or a Kolibri device
- SCORM quizzes made in Lumi, imported into Moodle

### Paid route

- Managed video hosting with adaptive streaming
- Hosted learning platform and cloud captioning with human review

## 6. Operate after deployment

- Learner report button on every lesson; fix captions within three working days
- Monthly: check broken files by comparing hashes with the manifest
- Takedown: removing a manifest line removes the lesson at next publish
- Annual review of dated content and consent

## 7. Risks and safeguards

| Problem | Safeguard |
|---|---|
| Speaker withdraws consent | Lessons mapped to speakers; one-step takedown |
| Caption errors in safety content | Second reviewer for safety lessons |
| Storage loss | Raw files on two drives, one off site |

## 8. Hand-over pack

- Cut list, scripts and manifest
- Caption review log
- Learner device test report

The deployment and operation steps are design guidance and have not been rehearsed.
