from rouge import Rouge



rouge = Rouge()



generated = "The cat sat on the mat."

reference = "The cat is sitting on the mat."



scores = rouge.get_scores(generated, reference)



print(scores)

