from wordfreq import zipf_frequency

def get_frequency(word: str, lang: str = "de") -> float:
    """
    Retorna a frequência da palavra na escala Zipf (0 a 8).
    Ex: 'der' -> ~7.8, 'apfel' -> ~4.5, 'xyz' -> 0.0
    """
    # zipf_frequency já cuida de buscar no banco de dados deles
    freq = zipf_frequency(word, lang)
    
    # Se quiser transformar em uma escala de 1 a 100 ou classes, faça aqui.
    # Vou retornar o valor cru por enquanto.
    return freq