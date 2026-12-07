# 배전공가 이상 탐지 (Wire Detection & Change Analysis)

동일 지점의 전주(Pole), 완금(Crossarm), 전선(Wire)을 YOLOv11l-seg로 분할한 뒤, 두 시점의 이미지를 비교해 설비가 새로 추가되거나 철거된 부분을 탐지하는 코드입니다.

> 이훈제, 김진성, 정세훈, 심춘보. (2025). 딥러닝 기반 객체 탐지를 활용한 배전공가 이상 탐지 모델 연구. *스마트미디어저널*, 14(8), 60–72.  
> [PDF](https://www.kism.or.kr/file/memoir/14_8_7.pdf) | [DOI](https://doi.org/10.30693/SMJ.2025.14.8.60) | [KCI](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?sereArticleSearchBean.artiId=ART003234567)

![변화 탐지 결과 예시](results/figures/change_detection_success.png)

## 데이터셋
- **구성:** 총 4,475장 (학습 3,585 / 검증 443 / 테스트 447)
- **라벨:** 3개 클래스 (`Wire`, `Crossarm`, `Pole`), 총 56,797개 객체
- *용량 및 보안 문제로 원본 데이터셋과 학습된 가중치 파일은 포함되어 있지 않습니다.*

## 객체 탐지 모델 비교
논문에 수록된 세그멘테이션 성능 비교 결과입니다. (최종 변화 탐지 파이프라인에는 **YOLOv11l-seg**를 사용했습니다.)

| Model | F1 | Precision | Recall | mAP50 | mAP50-95 |
|---|---|---|---|---|---|
| Mask R-CNN | 0.573 | 0.542 | 0.581 | 0.566 | 0.237 |
| ConvNeXt | 0.596 | 0.599 | 0.626 | 0.568 | 0.249 |
| YOLOv8l-seg | 0.828 | 0.865 | 0.826 | 0.830 | 0.457 |
| YOLOv9c-seg | 0.817 | 0.842 | 0.828 | 0.807 | 0.417 |
| **YOLOv11l-seg** | **0.820** | **0.864** | **0.810** | **0.830** | **0.449** |

## 디렉토리 구조

```text
├── notebooks/
│   ├── change_detection/    # YOLO + 2DCNN 기반 영상 비교 및 이상 탐지
│   ├── model_experiments/   # 모델별 학습 및 평가 (YOLO 시리즈, Mask R-CNN, ConvNeXt, RT-DETR 등)
│   ├── analysis/            # 실험 결과 시각화 및 데이터 증강
│   └── legacy/              # 초기 테스트 코드
├── scripts/                 # SIFT/ORB 특징점 매칭 및 YOLOv5 베이스라인 비교
└── results/figures/         # 결과 이미지