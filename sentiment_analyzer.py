import torch
from transformers import pipeline

class FinBERTSentimentAnalyzer:
    def __init__(self):
        # We use ProsusAI/finbert directly from HuggingFace
        # Device = 0 if GPU available else -1
        device = 0 if torch.cuda.is_available() else -1
        # Use return_all_scores=False by default to just get top sentiment
        self.nlp = pipeline("sentiment-analysis", model="ProsusAI/finbert", device=device)
        
    def analyze_texts(self, texts):
        """
        Takes a list of texts and returns a list of dictionaries with 'label' and 'score'.
        """
        if not texts:
            return []
            
        # Due to length limits of BERT, truncate just in case
        truncated_texts = [text[:512] for text in texts]
        results = self.nlp(truncated_texts)
        return results

    def analyze_dataframe(self, df, text_column):
        """
        Analyzes a pandas DataFrame containing a text column.
        Adds 'Sentiment' and 'Confidence' columns.
        """
        if df.empty or text_column not in df.columns:
            return df
            
        texts = df[text_column].tolist()
        results = self.analyze_texts(texts)
        
        sentiments = []
        scores = []
        
        for res in results:
            sentiments.append(res['label'])
            scores.append(res['score'])
        
        df['Sentiment'] = sentiments
        df['Confidence'] = scores
        
        return df
