def get_recommendation(mood):

    if mood=="Happy":
        return """
😊 Excellent Mood

✔ Continue exercising
✔ Maintain healthy sleep
✔ Learn a new skill
✔ Stay socially active
"""

    elif mood=="Sad":
        return """
😔 Low Mood Detected

✔ Listen to music
✔ Talk with loved ones
✔ Take a short walk
✔ Practice gratitude
"""

    elif mood=="Stressed":
        return """
😟 Stress Detected

✔ 10-minute meditation
✔ Deep breathing exercise
✔ Reduce screen time
✔ Take short breaks
"""

    elif mood=="Anxious":
        return """
😰 Anxiety Detected

✔ Yoga session
✔ Breathing exercise
✔ Journaling
✔ Relaxing music
"""

    else:
        return """
😐 Neutral Mood

✔ Stay hydrated
✔ Sleep well
✔ Maintain routine
"""