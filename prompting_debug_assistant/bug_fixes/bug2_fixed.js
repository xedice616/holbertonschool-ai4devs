// Return the average of the passing grades (grade >= 50) in a list.
// Return 0 when there is no passing grade.
function averagePassing(grades) {
  let sum = 0;
  let count = 0;

  for (const grade of grades) {
    if (grade >= 50) {
      sum += grade;
      count += 1;
    }
  }

  return count === 0 ? 0 : sum / count;
}

console.log(averagePassing([80, 40, 60, 20])); // expected 70

module.exports = averagePassing;
