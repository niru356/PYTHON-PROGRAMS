import time
import random 

sentences = [
    "The quick brown fox jumps over the lazy dog.",
    "She sells seashells by the seashore.",
    "How much wood would a woodchuck chuck if a woodchuck could chuck wood ?",
    "I scream, you scream, we all scream for ice cream.",
    "The rain in Spain stays mainly in the plain.",]
def typing_test():
    sentence = random.choice(sentences)
    print("Type the following sentence:")
    print(sentence)
    
    start_time = time.time()
    user_input = input()
    end_time = time.time()
    
    time_taken = end_time - start_time
    words_typed = len(user_input.split())
    accuracy = sum(1 for a, b in zip(sentence, user_input) if a == b) / len(sentence) * 100
    
    print(f"Time taken: {time_taken:.2f} seconds")
    print(f"Words per minute: {words_typed / (time_taken / 60):.2f}")
    print(f"Accuracy: {accuracy:.2f}%")
typing_test()