def calculate_retrieval_hit_rate(relevant_results: int, total_results: int) -> float:
    if total_results == 0:
        return 0.0
    return relevant_results / total_results
