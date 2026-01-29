# 🧭 ToneCraft


## ❓ ToneCraft가 뭐예요?

* **ToneCraft**는 사용자가 입력한 글을 기반으로 **문장 간 의미적 연결성(Coherence)**과 **감정 톤(Emotion)**을 함께 분석해 주는 텍스트 분석 프로젝트입니다.
* 단순한 점수 제공에 그치지 않고, 글의 구조와 감정 표현을 종합해 **점수 해석 규칙을 기반으로 한 자연어 피드백을 제공하는 것**을 목표로 합니다.
* 영어 에세이 및 문장 단위 글쓰기 연습에 활용할 수 있습니다.


## 🌐 웹사이트

* 로컬 실행 기반 프로젝트
* 공식 웹사이트는 준비 중입니다.


## 🙋‍♂️ 어떻게 사용하나요?

1. 분석하고 싶은 글을 문단 또는 문장 단위로 입력합니다.
2. 시스템이 문장을 분리하여 임베딩 기반 분석을 수행합니다.
3. **Coherence Score(논리적 일관성 점수)** 를 계산합니다.
4. **Emotion 분석 모델**을 통해 글의 전반적인 감정 분포를 추출합니다.
5. 감정 + 논리 구조를 종합한 자연어 피드백을 출력합니다.


## 🛠 주요 기능

1. **Coherence Score 계산**

   * 문장 임베딩 간 cosine similarity를 기반으로 문장 간 연결성을 수치화
   * 문장 간 편차를 고려한 안정성 보정 로직 적용

2. **Emotion 분석**

   * RoBERTa 기반 GoEmotions 모델 활용
   * 감정 분포, 강도, 변동성을 기준으로 글의 전반적인 감정 톤을 분석
   * 모델 출력 점수에 따라 감정 해석이 과도해지지 않도록 기준값(threshold)을 조정한 결과 안정성 확보

3. **자연어 피드백 생성**

   * 점수 나열이 아닌, 사람이 첨삭해 주는 듯한 피드백 제공
   * 감정 표현과 논리 구조를 함께 고려한 코멘트 생성


## 💻 설치 및 실행 방법

### 설치 절차

1. 레포지토리 클론

```
git clone https://github.com/your-username/ToneCraft.git
cd ToneCraft
```

2. 가상환경 생성 및 활성화

```
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

3. 의존성 설치

```
pip install -r requirements.txt
```

4. 실행

```
python app.py
```


## 🛠 기술 스택

* **언어**: Python
* **NLP / AI**:
  * sentence-transformers (all-MiniLM-L6-v2)
  * Hugging Face Transformers
  * SamLowe/roberta-base-go_emotions
* **수치 계산**: NumPy, scikit-learn
* **실행 환경**: 로컬 Python 환경


## 📚 참고 및 출처

* Sentence Transformers Documentation
* Hugging Face Transformers Documentation
* GoEmotions: A Dataset for Fine-Grained Emotion Classification



## 🔄 버전 및 업데이트 정보

* **현재 버전**: 1.0.0
* **최신 업데이트**: 2024년 8월
* **다음 업데이트 예정 기능**:
  * threshold 자동 조정
  * 문단 단위 coherence 분석
  * 영어/한국어 혼합 텍스트 대응
  * 피드백 스타일 선택 기능


## ❓ FAQ

* **Q1. 점수가 낮으면 글이 나쁜 건가요?**

  A. 아닙니다. ToneCraft는 개선 포인트를 찾기 위한 도구이며, 창의적인 글은 낮은 coherence를 가질 수도 있습니다.

* **Q2. 학습 데이터로 내 글이 사용되나요?**

  A. 아니요. 모든 분석은 로컬에서 수행되며 데이터는 저장되지 않습니다.
