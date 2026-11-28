"""Use filter() and lambda to extract vowels from "programming"."""

word = "Hello"
vowel_returner = filter(lambda character : character in "aeiou", word)
