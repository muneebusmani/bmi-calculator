from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    """Home page route that handles BMI calculation and optional body fat."""
    bmi = None
    category = None
    error = None
    body_fat = None

    tdee = None
    cut_calories = None
    bulk_calories = None
    onerm = None
    macros = None
    water_intake = None

    if request.method == "POST":
        form_type = request.form.get("form_type")
        
        try:
            if form_type == "bmi":
                weight = float(request.form.get("weight"))
                height_cm = float(request.form.get("height"))
                body_fat_input = request.form.get("body_fat")
                
                if body_fat_input:
                     body_fat = float(body_fat_input)

                if weight <= 0 or height_cm <= 0:
                    error = "Please enter positive values for weight and height."
                elif body_fat is not None and (body_fat < 0 or body_fat > 100):
                     error = "Please enter a valid body fat percentage (0-100)."
                else:
                    height_m = height_cm / 100
                    bmi = round(weight / (height_m ** 2), 2)

                    if bmi < 18.5:
                        category = "Underweight"
                    elif 18.5 <= bmi < 24.9:
                        category = "Normal Weight"
                    elif 25 <= bmi < 29.9:
                        category = "Overweight"
                    else:
                        category = "Obese"

            elif form_type == "calories":
                weight = float(request.form.get("weight"))
                height_cm = float(request.form.get("height"))
                age = int(request.form.get("age"))
                gender = request.form.get("gender")
                activity_mode = request.form.get("activity_mode")

                if weight <= 0 or height_cm <= 0 or age <= 0:
                    error = "Please enter positive values for age, weight, and height."
                else:
                    # Mifflin-St Jeor Equation for BMR
                    bmr = (10 * weight) + (6.25 * height_cm) - (5 * age)
                    if gender == "male":
                        bmr += 5
                    else:
                        bmr -= 161

                    tdee = 0

                    if activity_mode == "simple":
                        activity = request.form.get("activity")
                        activity_multipliers = {
                            "sedentary": 1.2,
                            "lightly_active": 1.375,
                            "moderately_active": 1.55,
                            "very_active": 1.725
                        }
                        multiplier = activity_multipliers.get(activity, 1.2)
                        tdee = int(bmr * multiplier)

                    elif activity_mode == "advanced":
                        # Get lists of job/activity inputs
                        job_activities = request.form.getlist("job_activity")
                        job_hours_list = request.form.getlist("job_hours")
                        
                        # Get lists of exercise inputs
                        exercise_intensities = request.form.getlist("exercise_intensity")
                        exercise_days_list = request.form.getlist("exercise_days")
                        exercise_durations_list = request.form.getlist("exercise_duration")

                        # 1. Base TDEE from Job/Daily Activity (Weighted Average)
                        job_multipliers = {
                            "sedentary": 1.2,       # Student / Desk Job
                            "lightly_active": 1.375, # Teacher / Retail (Standing)
                            "active": 1.55,          # Manual Labor / Waiter
                            "very_active": 1.725     # Construction / Athlete
                        }
                        
                        total_weighted_activity = 0
                        total_job_hours = 0
                        
                        num_jobs = len(job_activities)
                        for i in range(num_jobs):
                            try:
                                activity_type = job_activities[i]
                                hours = float(job_hours_list[i] or 0)
                                multi = job_multipliers.get(activity_type, 1.2)
                                
                                total_weighted_activity += (multi * hours)
                                total_job_hours += hours
                            except (ValueError, IndexError):
                                continue

                        # Calculate remaining time as Sleep/Rest (Multiplier 1.0)
                        sleep_hours = max(0, 24 - total_job_hours)
                        total_weighted_activity += (1.0 * sleep_hours)
                        
                        # Weighted Average Multiplier
                        weighted_multiplier = total_weighted_activity / 24
                        base_tdee = bmr * weighted_multiplier

                        # 2. Exercise Calories (Sum of all exercises)
                        daily_exercise_calories = 0
                        met_values = {
                            "low": 3.0,    # Walking, Yoga
                            "medium": 5.0, # Jogging, Gym
                            "high": 8.0    # Sprinting, HIIT
                        }

                        # Loop through up to the number of rows provided
                        num_exercises = len(exercise_intensities)
                        for i in range(num_exercises):
                            try:
                                intensity = exercise_intensities[i]
                                days = float(exercise_days_list[i] or 0)
                                duration = float(exercise_durations_list[i] or 0)
                                
                                met = met_values.get(intensity, 3.0)
                                
                                # Calories per session
                                calories_per_session = (met * 3.5 * weight) / 200 * duration
                                
                                # Weekly calories for this exercise / 7 = Daily average
                                daily_exercise_calories += (calories_per_session * days) / 7
                            except (ValueError, IndexError):
                                continue # Skip invalid rows

                        tdee = int(base_tdee + daily_exercise_calories)

                    cut_calories = tdee - 500
                    bulk_calories = tdee + 500

            elif form_type == 'macros':
                daily_calories = int(request.form.get('daily_calories'))
                diet_type = request.form.get('diet_type')
                
                # Ratios: (Protein, Carbs, Fats)
                ratios = {
                    'balanced': (0.30, 0.40, 0.30),
                    'low_carb': (0.40, 0.20, 0.40),
                    'high_protein': (0.45, 0.35, 0.20),
                    'keto': (0.20, 0.05, 0.75)
                }
                
                p_ratio, c_ratio, f_ratio = ratios.get(diet_type, (0.30, 0.40, 0.30))
                
                macros = {
                    'protein': int((daily_calories * p_ratio) / 4),
                    'carbs': int((daily_calories * c_ratio) / 4),
                    'fats': int((daily_calories * f_ratio) / 9)
                }

            elif form_type == 'water':
                try:
                    weight = float(request.form.get('weight'))
                    exercise_duration = float(request.form.get('exercise_duration'))
                    
                    # Logic: 35ml per kg + 500ml for every 30 mins exercise
                    base_water = weight * 0.035
                    exercise_water = (exercise_duration / 30) * 0.5
                    
                    water_intake = round(base_water + exercise_water, 2)
                except (ValueError, TypeError):
                    error = "Invalid input for water calculation."

            elif form_type == '1rm':
                try:
                    lift_weight = float(request.form.get('lift_weight'))
                    lift_reps = float(request.form.get('lift_reps'))
                    
                    # Epley Formula: Weight * (1 + Reps/30)
                    onerm = round(lift_weight * (1 + lift_reps / 30), 2)
                except (ValueError, TypeError):
                    error = "Invalid input for 1RM calculation."

        except (ValueError, TypeError):
             error = "Invalid input. Please enter numbers only."

    return render_template("index.html", bmi=bmi, category=category, error=error, body_fat=body_fat, tdee=tdee, cut_calories=cut_calories, bulk_calories=bulk_calories, macros=macros, water_intake=water_intake, onerm=onerm)


if __name__ == "__main__":
    app.run(debug=True)
