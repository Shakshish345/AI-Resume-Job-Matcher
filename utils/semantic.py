
from sentence_transformers import SentenceTransformer, util

# Load the AI model
model = SentenceTransformer("all-MiniLM-L6-v2")


def calculate_semantic_similarity(resume_text, job_description):

    # Convert both texts into numerical embeddings
    resume_embedding = model.encode(resume_text, convert_to_tensor=True)
    job_embedding = model.encode(job_description, convert_to_tensor=True)

    # Calculate cosine similarity
    similarity = util.cos_sim(
        resume_embedding,
        job_embedding
    ).item()

    # Convert into percentage
    score = max(0, similarity * 100)

    return round(score, 2)
