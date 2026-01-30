
---

## 🔹 ตอนที่ 4 : การพัฒนาโปรแกรม

### student.py
```python
class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def calculate_grade(self):
        if self.score >= 80:
            return "A"
        elif self.score >= 70:
            return "B"
        elif self.score >= 60:
            return "C"
        elif self.score >= 50:
            return "D"
        else:
            return "F"
