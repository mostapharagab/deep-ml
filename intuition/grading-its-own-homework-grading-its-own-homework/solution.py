def honest_score(predictions, answers, trained_on):
    # predictions: what the model guessed for each of this month's customers, 1 = comes back, 0 = doesn't (a numpy array)
    # answers: what each customer really did, 1 = came back, 0 = didn't (a numpy array)
    # trained_on: 1 where the model was trained on that customer (it saw the answer), else 0 (a numpy array)
    # return the model's score: higher is better
    mask = trained_on == 0
    predictions = predictions[mask]

    answers = answers[mask]
    total = 0
    for x,y in zip(predictions, answers):
        if x == y:
            total+=1

    return total/len(answers)


    
