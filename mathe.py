import random
from fpdf import FPDF

class MathProblemGenerator:
    def __init__(self):
        pass

    def get_division_tuple(self):
        """Returns (dividend, divisor) where dividend / divisor is an integer."""
        divisor = random.randint(2, 9)
        quotient = random.randint(2, 12)
        dividend = divisor * quotient
        return dividend, divisor

    def generate_problem(self):
        """
        Generates a math problem string and its answer.
        Ensures divisions have no remainder.
        Structure matches complex examples like (45/5)+3*(7+3).
        """
        templates = [
            self._template_1,
            self._template_2,
            self._template_3,
            self._template_4,
            self._template_5
        ]
        return random.choice(templates)()

    # Template: (A / B) + C * (D + E)
    def _template_1(self):
        div_top, div_bot = self.get_division_tuple()
        mult = random.randint(2, 9)
        add1 = random.randint(1, 20)
        add2 = random.randint(1, 20)
        
        expression = f"({div_top} / {div_bot}) + {mult} * ({add1} + {add2})"
        # Calculate answer safely
        answer = int((div_top / div_bot) + mult * (add1 + add2))
        return expression, answer

    # Template: A * (B + C) - (D / E)
    def _template_2(self):
        div_top, div_bot = self.get_division_tuple()
        mult = random.randint(2, 9)
        add1 = random.randint(2, 15)
        add2 = random.randint(2, 15)
        
        expression = f"{mult} * ({add1} + {add2}) - ({div_top} / {div_bot})"
        answer = int(mult * (add1 + add2) - (div_top / div_bot))
        return expression, answer

    # Template: (A + B) / C + D * E
    # Here A+B must be divisible by C
    def _template_3(self):
        divisor = random.randint(2, 9)
        quotient = random.randint(2, 15)
        total_sum = divisor * quotient
        
        # Split total_sum into A + B
        part_a = random.randint(1, total_sum - 1)
        part_b = total_sum - part_a
        
        mult1 = random.randint(2, 12)
        mult2 = random.randint(2, 12)
        
        expression = f"({part_a} + {part_b}) / {divisor} + {mult1} * {mult2}"
        answer = int(((part_a + part_b) / divisor) + mult1 * mult2)
        return expression, answer

    # Template: A + B * C - D / E
    def _template_4(self):
        div_top, div_bot = self.get_division_tuple()
        a = random.randint(10, 100)
        b = random.randint(2, 12)
        c = random.randint(2, 12)
        
        expression = f"{a} + {b} * {c} - {div_top} / {div_bot}"
        answer = int(a + b * c - (div_top / div_bot))
        return expression, answer

    # Template: (A * B) / C + (D - E)
    # A * B must be divisible by C
    def _template_5(self):
        divisor = random.randint(2, 9)
        quotient = random.randint(2, 20)
        target = divisor * quotient
        
        # Find factors for target (A * B = target)
        factors = []
        for i in range(1, int(target**0.5) + 1):
            if target % i == 0:
                factors.append(i)
        
        factor_a = random.choice(factors)
        factor_b = target // factor_a
        
        d = random.randint(20, 50)
        e = random.randint(1, 19)
        
        expression = f"({factor_a} * {factor_b}) / {divisor} + ({d} - {e})"
        answer = int((factor_a * factor_b) / divisor + (d - e))
        return expression, answer

def create_pdf(filename, num_problems=30):
    pdf = FPDF()
    gen = MathProblemGenerator()
    
    # --- Questions Page ---
    pdf.add_page()
    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, "Cálculos de práctica matemática", ln=True, align='C')
    pdf.set_font("Arial", "I", 10)
    # Using latin-1 encoding to handle Spanish accents correctly in FPDF
    subtitle = "Resuelve lo siguiente. Todas las divisiones dan como resultado números enteros."
    pdf.cell(0, 10, subtitle.encode('latin-1', 'replace').decode('latin-1'), ln=True, align='C')
    pdf.ln(5)
    
    pdf.set_font("Courier", "", 12)
    
    problems = []
    
    # Generate problems
    for i in range(1, num_problems + 1):
        expr, ans = gen.generate_problem()
        problems.append((i, expr, ans))
        
        # Format: "1.  (45/5) + 3..."
        pdf.cell(0, 10, f"{i}.   {expr} =", ln=True)
        
    # --- Answer Key Page ---
    pdf.add_page()
    pdf.set_font("Arial", "B", 16)
    # Translated "Answer Key" to "Soluciones"
    pdf.cell(0, 10, "Soluciones", ln=True, align='C')
    pdf.ln(5)
    
    pdf.set_font("Courier", "", 11)
    
    # 2 columns for answers
    col_width = 90
    start_y = pdf.get_y()
    
    for idx, (num, expr, ans) in enumerate(problems):
        # Determine column (0 or 1)
        col = idx % 2
        # Determine row in column
        row = idx // 2
        
        x_pos = 10 + (col * col_width)
        y_pos = start_y + (row * 8)
        
        pdf.set_xy(x_pos, y_pos)
        pdf.cell(col_width, 8, f"{num}. {ans}")

    pdf.output(filename)
    print(f"Success! PDF created: {filename}")

if __name__ == "__main__":
    print("Starting batch generation...")
    # Loop from 1 to 10
    for i in range(1, 11):
        # Create a unique filename for each iteration
        current_filename = f"training_calculations_{i}.pdf"
        create_pdf(current_filename)
    print("All 10 PDFs generated.")
