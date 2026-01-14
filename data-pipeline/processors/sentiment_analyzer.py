"""
감성 분석기
BERT 기반 리뷰 감성 분석
"""

from transformers import pipeline, AutoTokenizer, AutoModelForSequenceClassification
from typing import List, Dict, Any, Tuple
import torch


class SentimentAnalyzer:
    """BERT 기반 감성 분석"""

    def __init__(self, model_name: str = "nlptown/bert-base-multilingual-uncased-sentiment"):
        """
        Args:
            model_name: HuggingFace 모델 이름
        """
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForSequenceClassification.from_pretrained(model_name)
        self.sentiment_pipeline = pipeline(
            "sentiment-analysis",
            model=self.model,
            tokenizer=self.tokenizer,
            device=0 if torch.cuda.is_available() else -1,
        )

    def analyze(self, text: str) -> Dict[str, Any]:
        """
        단일 텍스트 감성 분석

        Args:
            text: 분석할 텍스트

        Returns:
            감성 분석 결과 (점수, 레이블)
        """
        # 텍스트가 너무 길면 잘라서 분석
        max_length = 512
        if len(text) > max_length:
            text = text[:max_length]

        result = self.sentiment_pipeline(text)[0]

        # 1-5 별점을 0-1 점수로 변환
        label = result["label"]  # "1 star" ~ "5 stars"
        stars = int(label.split()[0])
        score = (stars - 1) / 4  # 0.0 ~ 1.0

        return {
            "score": score,
            "label": label,
            "confidence": result["score"],
            "sentiment": "positive" if score > 0.6 else "negative" if score < 0.4 else "neutral",
        }

    def analyze_batch(self, texts: List[str]) -> List[Dict[str, Any]]:
        """
        여러 텍스트 일괄 감성 분석

        Args:
            texts: 분석할 텍스트 리스트

        Returns:
            감성 분석 결과 리스트
        """
        return [self.analyze(text) for text in texts]

    def extract_keywords(self, texts: List[str], sentiment: str = "all") -> Tuple[List[str], List[str]]:
        """
        긍정/부정 키워드 추출

        Args:
            texts: 분석할 텍스트 리스트
            sentiment: 필터 (positive, negative, all)

        Returns:
            (긍정 키워드, 부정 키워드) 튜플
        """
        positive_keywords = []
        negative_keywords = []

        # TODO: 키워드 추출 로직 구현
        # - TF-IDF 기반 키워드 추출
        # - 명사/형용사 추출
        # - 감성별 분류

        return positive_keywords, negative_keywords


class PlaceExtractor:
    """NER 기반 장소명 추출"""

    def __init__(self):
        self.ner_pipeline = pipeline(
            "ner",
            model="dslim/bert-base-NER",
            aggregation_strategy="simple",
        )

        # 한국 지역명 사전
        self.korean_places = {
            "서울": ["Seoul", "Gangnam", "Hongdae", "Myeongdong", "Itaewon"],
            "부산": ["Busan", "Haeundae", "Gamcheon", "Jagalchi"],
            "제주": ["Jeju", "Jejudo", "Seogwipo", "Hallasan"],
            "경주": ["Gyeongju", "Bulguksa", "Seokguram"],
            "인천": ["Incheon", "Songdo"],
        }

    def extract(self, text: str) -> List[Dict[str, Any]]:
        """
        텍스트에서 장소명 추출

        Args:
            text: 분석할 텍스트

        Returns:
            추출된 장소 리스트
        """
        entities = self.ner_pipeline(text)
        places = []

        for entity in entities:
            if entity["entity_group"] == "LOC":
                places.append(
                    {
                        "name": entity["word"],
                        "confidence": entity["score"],
                        "start": entity["start"],
                        "end": entity["end"],
                    }
                )

        return places
