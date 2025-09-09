def create_search_word(canonical_name, popular_name):
    """canonical_nameとpopular_nameからsearch_wordを生成"""
    if canonical_name and popular_name:
        return f"{canonical_name},{popular_name}"
    elif canonical_name:
        return canonical_name
    elif popular_name:
        return popular_name
    else:
        return ""