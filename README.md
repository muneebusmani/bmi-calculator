# BMI Calculator & Fitness Tracker

A comprehensive Flask-based web application that provides multiple fitness and health calculation tools in one platform. Calculate your BMI, daily calorie needs, macronutrient distribution, water intake, and one-rep max for weightlifting.

## Features

### 🏋️ BMI Calculator
- Calculate Body Mass Index based on weight and height
- Optional body fat percentage input
- Automatic categorization (Underweight, Normal Weight, Overweight, Obese)

### 🔥 TDEE Calculator (Total Daily Energy Expenditure)
Two calculation modes:

**Simple Mode:**
- Quick estimation based on activity level
- Uses Mifflin-St Jeor equation for BMR
- Activity multipliers for different lifestyle levels

**Advanced Mode:**
- Detailed calculation with multiple daily activities
- Weighted average based on time spent in each activity
- Exercise-specific calorie burn using MET values
- Supports multiple job/daily activities and exercise routines

### 📊 Calorie Goals
- Automatic cutting calories calculation (-500 from TDEE)
- Automatic bulking calories calculation (+500 from TDEE)

### 🍽️ Macro Calculator
Calculate optimal macronutrient distribution for:
- Balanced Diet (30% Protein, 40% Carbs, 30% Fats)
- Low-Carb Diet (40% Protein, 20% Carbs, 40% Fats)
- High-Protein Diet (45% Protein, 35% Carbs, 20% Fats)
- Keto Diet (20% Protein, 5% Carbs, 75% Fats)

### 💧 Water Intake Calculator
- Base calculation: 35ml per kg of body weight
- Additional 500ml per 30 minutes of exercise
- Personalized daily water intake recommendations

### 💪 1RM Calculator (One-Rep Max)
- Calculate maximum lifting capacity using the Epley formula
- Input: Weight lifted and number of repetitions
- Output: Estimated one-rep max

## Technologies Used

- **Backend:** Python 3.x, Flask
- **Frontend:** HTML, Jinja2 templating
- **Calculations:** 
  - Mifflin-St Jeor Equation (BMR)
  - MET Values (Exercise calories)
  - Epley Formula (1RM)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/bmi-calculator.git
cd bmi-calculator
```

2. Create a virtual environment (optional but recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install flask
```

## Usage

1. Run the application:
```bash
python app.py
```

2. Open your browser and navigate to:
```
http://127.0.0.1:5000
```

3. Use the various calculators by filling out the respective forms

## Project Structure

```
bmi-calculator/
│
├── app.py              # Main Flask application
├── templates/
│   └── index.html      # Main HTML template
├── static/             # Static files (CSS, JS, images)
├── README.md           # Project documentation
└── LICENSE             # MIT License
```

## Input Validation

The application includes comprehensive input validation:
- Positive value checks for weight, height, and age
- Body fat percentage range validation (0-100%)
- Error handling for invalid inputs
- Type checking for numerical inputs

## Formulas Used

### BMI Calculation
```
BMI = weight (kg) / (height (m))²
```

### BMR (Basal Metabolic Rate) - Mifflin-St Jeor
```
Men: BMR = (10 × weight) + (6.25 × height) - (5 × age) + 5
Women: BMR = (10 × weight) + (6.25 × height) - (5 × age) - 161
```

### TDEE (Total Daily Energy Expenditure)
```
TDEE = BMR × Activity Multiplier + Exercise Calories
```

### Exercise Calories (MET-based)
```
Calories = (MET × 3.5 × weight) / 200 × duration (minutes)
```

### 1RM (One-Rep Max) - Epley Formula
```
1RM = Weight × (1 + Reps/30)
```

## Future Enhancements

- [ ] User authentication and profile management
- [ ] Progress tracking over time
- [ ] Database integration for saving calculations
- [ ] Data visualization with charts
- [ ] Mobile-responsive design improvements
- [ ] Export results to PDF
- [ ] Additional diet plans and meal suggestions

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Author

Muneeb

## Acknowledgments

- Nutritional formulas based on established scientific research
- MET values from standard exercise physiology references
- Flask framework documentation and community

---

**Note:** This application provides estimates for educational purposes. Always consult with healthcare professionals for personalized health and fitness advice.