let currentQuestion = null;
let answered = false;

async function loadQuestion() {
  try {
    const response = await fetch('/api/question');
    if (!response.ok) throw new Error('Could not load question');
    currentQuestion = await response.json();
    document.getElementById('question').textContent = currentQuestion.question;
    const answers = document.getElementById('answers');
    answers.replaceChildren();
    currentQuestion.options.forEach((option, index) => {
      const button = document.createElement('button');
      button.className = 'answer';
      button.textContent = `${String.fromCharCode(65 + index)}. ${option}`;
      button.addEventListener('click', () => checkAnswer(index));
      answers.appendChild(button);
    });
  } catch (error) {
    document.getElementById('question').textContent = 'Could not load the question. Please refresh.';
    console.error(error);
  }
}

async function checkAnswer(selected) {
  if (answered || !currentQuestion) return;
  answered = true;
  const buttons = [...document.querySelectorAll('.answer')];
  buttons.forEach(button => button.disabled = true);
  const feedback = document.getElementById('feedback');
  try {
    const response = await fetch('/api/check', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({id: currentQuestion.id, selected})
    });
    if (!response.ok) throw new Error('Could not check answer');
    const result = await response.json();
    buttons[result.correct_answer].classList.add('correct');
    if (result.correct) {
      feedback.textContent = '🎉 Correct! You know your Docker!';
    } else {
      buttons[selected].classList.add('wrong');
      feedback.textContent = 'Not quite! The correct answer is highlighted.';
    }
  } catch (error) {
    feedback.textContent = 'Could not check your answer. Please try again.';
    answered = false;
    buttons.forEach(button => button.disabled = false);
    console.error(error);
  }
}

loadQuestion();
