// Return the average of the passing grades (grade >= 50) in a list.
function averagePassing(grades) {
  let sum = 0;

  for (const grade of grades) {
    if (grade >= 50) {
      sum += grade;
    }
  }

  return sum / grades.length;
}

console.log(averagePassing([80, 40, 60, 20])); // expected 70

module.exports = averagePassing;
