// ----------------------------
// Simple Calculator - JavaScript port of the original Tkinter version
// Keeps the same behaviour: addition, subtraction, multiplication,
// division, percentage, square, square root, sign change, decimals,
// clear, backspace and equals.
// ----------------------------

let expression = ""; // keeps track of what the user has "typed"

const display = document.getElementById("display");

// ----------------------------
// Display helpers
// ----------------------------
function updateDisplay() {
  display.textContent = expression === "" ? "0" : expression;
}

function buttonClick(value) {
  expression += String(value);
  updateDisplay();
}

function clearDisplay() {
  expression = "";
  updateDisplay();
}

function backspace() {
  expression = expression.slice(0, -1);
  updateDisplay();
}

// Turns a float like 5.0 into "5" but keeps real decimals like 5.25,
// mirroring the Python clean_number() helper.
function cleanNumber(number) {
  if (Number.isInteger(number)) {
    return String(number);
  }
  // Avoid floating point artifacts (e.g. 0.1 + 0.2) the same way
  // Python's float formatting mostly avoids them for simple cases.
  return String(parseFloat(number.toPrecision(12)));
}

// Safely evaluates a basic arithmetic expression made only of
// digits, ".", "+", "-", "*", "/", "(" and ")". This replaces
// Python's eval() but only ever allows arithmetic, never arbitrary code.
function safeEvaluate(expr) {
  const calcExpression = expr.replace(/×/g, "*").replace(/÷/g, "/");

  if (!/^[0-9+\-*/.() ]*$/.test(calcExpression) || calcExpression.trim() === "") {
    throw new Error("Invalid expression");
  }

  // eslint-disable-next-line no-new-func
  const result = Function('"use strict"; return (' + calcExpression + ")")();

  if (typeof result !== "number" || !isFinite(result)) {
    throw new Error("Invalid result");
  }
  return result;
}

function calculateResult() {
  try {
    const result = safeEvaluate(expression);
    expression = cleanNumber(result);
  } catch (err) {
    expression = "Error";
  }
  updateDisplay();
}

function squareRoot() {
  try {
    const number = parseFloat(expression);
    if (isNaN(number) || number < 0) {
      expression = "Error";
    } else {
      expression = cleanNumber(Math.sqrt(number));
    }
  } catch (err) {
    expression = "Error";
  }
  updateDisplay();
}

function squareNumber() {
  try {
    const number = parseFloat(expression);
    if (isNaN(number)) throw new Error("NaN");
    expression = cleanNumber(number ** 2);
  } catch (err) {
    expression = "Error";
  }
  updateDisplay();
}

function percent() {
  try {
    const number = parseFloat(expression);
    if (isNaN(number)) throw new Error("NaN");
    expression = cleanNumber(number / 100);
  } catch (err) {
    expression = "Error";
  }
  updateDisplay();
}

function toggleSign() {
  try {
    const number = parseFloat(expression);
    if (isNaN(number)) throw new Error("NaN");
    expression = cleanNumber(number * -1);
  } catch (err) {
    expression = "Error";
  }
  updateDisplay();
}

// ----------------------------
// Button wiring
// ----------------------------
document.querySelectorAll(".btn").forEach((btn) => {
  btn.addEventListener("click", () => {
    const value = btn.dataset.value;
    const action = btn.dataset.action;

    if (value !== undefined) {
      buttonClick(value);
      return;
    }

    switch (action) {
      case "clear":
        clearDisplay();
        break;
      case "backspace":
        backspace();
        break;
      case "sqrt":
        squareRoot();
        break;
      case "square":
        squareNumber();
        break;
      case "percent":
        percent();
        break;
      case "sign":
        toggleSign();
        break;
      case "equals":
        calculateResult();
        break;
      default:
        break;
    }
  });
});

// ----------------------------
// Keyboard support (mirrors the Tkinter key bindings)
// ----------------------------
document.addEventListener("keydown", (event) => {
  const key = event.key;

  if (/^[0-9]$/.test(key)) {
    buttonClick(key);
  } else if (key === "+") {
    buttonClick("+");
  } else if (key === "-") {
    buttonClick("-");
  } else if (key === "*") {
    buttonClick("×");
  } else if (key === "/") {
    event.preventDefault(); // stop the browser's quick-find from opening
    buttonClick("÷");
  } else if (key === ".") {
    buttonClick(".");
  } else if (key === "%") {
    percent();
  } else if (key === "Enter") {
    calculateResult();
  } else if (key === "Backspace") {
    backspace();
  } else if (key === "Escape") {
    clearDisplay();
  }
});

// Initial paint
updateDisplay();
