from transformers import pipeline

classifier = pipeline("sentiment-analysis")
print(classifier(["i hate myself", "i do not care anymore", "bb", "bitch", "humanity is soo messed up it is great", "i fucking love being soo depressed"]))