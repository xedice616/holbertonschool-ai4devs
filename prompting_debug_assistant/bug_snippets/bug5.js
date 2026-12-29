// Return the n highest scores, from highest to lowest,
// without changing the list that was passed in.
function topScores(scores, n) {
  scores.sort();
  scores.reverse();
  return scores.slice(0, n);
}

const scores = [9, 100, 25, 80];
console.log(topScores(scores, 2)); // expected [ 100, 80 ]
console.log(scores); // expected [ 9, 100, 25, 80 ]

module.exports = topScores;
