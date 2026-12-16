#include "calculator.h"

void Calculator::getTok()
{
	/* если в исходной строке не осталось
	   символов, то конец ввода */
	if (expression.size() == 0)
	{
		curr_tok = END;
		return;
	}

	unsigned char tok = expression[0];

	/* проверяем, является ли символ началом некого числа;
	   символы ',' и '.' учитываются для вещественных
       чисел с нулевой целой частью */
	if (isdigit(tok) || tok == ',' || tok == '.')
	{
		std::string number;
		size_t decimal_point_count = 0;

		if (tok == ',' || tok == '.')
		{
			number += "0.";
			expression.erase(0, 1);
			decimal_point_count++;
		}

		size_t amount_to_erase = 0;

		/* вводим оставшуюся часть числа,
		   пока
		   - количество '.' и ',' в нем меньше 2;
		   - пока не будут перебраны все оставшиеся
		     символы;
		   - пока не найдется что-то кроме цифры */
		for (auto c : expression)
		{
			if (isalpha(c) || 
			    (!isdigit(c) && c != '.' && c != ','))
				break;

			if (c == '.' || c == ',')
			{
				decimal_point_count++;

				if (decimal_point_count > 1)
					break;
			}

			number += c;
			amount_to_erase++;
		}

		/* удаляем получившийся токен из выражения */
		expression.erase(0, amount_to_erase);

		/* если в числе несколько '.' или ',',
		   то это некорректный ввод */
		if (decimal_point_count > 1)
			curr_tok = NONE;
		else
		{
			num = stod(number);
			curr_tok = NUM;
		}
	}
	/* проверяем, является ли символ началом
	   названия функции */
	else if (isalpha(tok))
	{
		std::string nm;
		size_t amount_to_erase = 0;

		/* вводим оставшуюся часть названия функции,
		   пока
		   - пока не будут перебраны все оставшиеся
			 символы;
		   - пока не найдется что-то кроме буквы */
		for (auto c : expression)
		{
			if (!isalpha(c))
				break;

			nm += tolower(c);
			amount_to_erase++;
		}

		expression.erase(0, amount_to_erase);

		/* выбираем нужный тип токена;
		   если не подходит ни один из вариантов,
		   то ввод выражения некорректный */
		if (!nm.std::string::compare("sin"))
		{
			name = nm;
			curr_tok = SIN;
		}
		else if (!nm.std::string::compare("cos"))
		{
			name = nm;
			curr_tok = COS;
		}
		else if (!nm.std::string::compare("tan"))
		{
			name = nm;
			curr_tok = TAN;
		}
		else
			curr_tok = NONE;
	}
	else if (tok == '(' || tok == ')' ||
		tok == '+' || tok == '-' ||
		tok == '*' || tok == '/' ||
		tok == '^')
	{
		expression.erase(0, 1);
		curr_tok = TokenType(tok);
	}
	else if (isspace(tok))
	{
		expression.erase(0, 1);
		getTok();
	}
	/* если попался незнакомый символ,
	   то это некорретный ввод */
	else
	{
		expression.erase(0, 1);
		curr_tok = NONE;
	}
}


double Calculator::additiveExpr()
{
	/* вызываем функцию-член для правила
	   <мультипликативное выражения>, чтобы
	   получить значение первого члена
	   аддитивного выражения */
	double res = multExpr();

	/* следующую часть функции-члена зацикливаем,
	   чтобы было возможно вычислять значение
	   аддитивного выражения из множества
	   его членов */
	for (;;)
	{
		/* в зависимости от оператора прибавляем или
		   вычитаем из первого члена аддитивного выражения
		   следующий, который получаем тем же способом */
		if (error != OK)
			return res;
		else if (curr_tok == PLUS)
			res += multExpr();
		else if (curr_tok == MIN)
			res -= multExpr();
		else
			return res;
	}
}


double Calculator::multExpr()
{
	double res = expExpr();

	for (;;)
	{
		if (error != OK)
			return res;
		else if (curr_tok == MULT)
			res *= expExpr();
		else if (curr_tok == DIV)
		{
			double div = expExpr();

			/* проверяем, равен ли делитель 0;
			   если да, это ошибка - "деление на 0" */
			if (div == 0)
			{
				error = DIV_0;
				return res;
			}

			res /= div;
		}
		else
			return res;
	}
}


double Calculator::expExpr()
{
	double res = operand();

	for (;;)
	{
		if (error != OK)
			return res;
		else if (curr_tok == EXP)
		{
			double val = operand();

			/* проверяем, если возводимое число
			   отрицательное, а степень - дробная,
			   то это ошибка — "извлечение корня из
			   отрицательного числа" */
			if (res < 0 && trunc(val) != val)
			{
				error = NEG_ROOT;
				return -1;
			}

			res = pow(res, val);
		}
		else
			return res;
	}
}


double Calculator::operand()
{
	/* сохраняем тип текущего токена для
	   дальнейших проверок */
	TokenType temp_tok = curr_tok;

	/* запрашиваем следующий токен, если необходимо */
	getTok();

	/* если текущий токен — числовое значение,
	   то запрашиваем следующий токен */
	if (curr_tok == NUM)
	{
		/* запрашиваем следующий токен */
		getTok();

		/* если текущий токен является
		   название функции, левосторонней
		   скобкой или не имеет типа,
		   то это некорректный ввод */
		if (curr_tok == NONE || 
			curr_tok == SIN || curr_tok == COS || curr_tok == TAN ||
			curr_tok == LP)
		{
			error = INVALID_INPUT;
			return -1;
		}

		return num;
	}
	/* если текущий токен — (унарный) оператор минус,
	   возвращаем числовое значение со знаком минус */
	else if (curr_tok == MIN)
	{
		/* если предыдущий токен — оператор,
		   то это некорретный ввод */
		if (temp_tok == MIN || temp_tok == PLUS ||
			temp_tok == MULT || temp_tok == DIV || temp_tok == EXP)
		{
			error = INVALID_INPUT;
			return -1;
		}

		return -operand();
	}
	/* если текущий токен — (унарный) оператор плюс,
	   возвращаем числовое значение со знаком плюс */
	else if (curr_tok == PLUS)
	{
		/* если предыдущий токен — оператор,
		   то это некорретный ввод */
		if (temp_tok == MIN || temp_tok == PLUS ||
			temp_tok == MULT || temp_tok == DIV || temp_tok == EXP)
		{
			error = INVALID_INPUT;
			return -1;
		}
		
		return operand();
	}
	else if (curr_tok == MULT ||
			 curr_tok == DIV || 
			 curr_tok == EXP)
	{
		/* если предыдущий токен — оператор,
		   то это некорретный ввод */
		if (temp_tok == MIN || temp_tok == PLUS ||
			temp_tok == MULT || temp_tok == DIV || temp_tok == EXP)
		{
			error = INVALID_INPUT;
			return -1;
		}

		return operand();
	}
	/* если текущий токен — левая скобка,
	   то обрабатываем все, что находится после нее и
	   до ближайшей правой скобки, как аддитивное выражение */
	else if (curr_tok == LP)
	{
		double res = additiveExpr();

		/* если в выражении в скобках
		   была найдена ошибка, то выходим из
		   фукнции */
		if (error == INVALID_INPUT)
			return -1;

		if (curr_tok == RP)
		{
			getTok();

			/* если сразу после закрывающей скобки
			   идет число, функция или
			   неопознанный токен, то это
			   некорректынй ввод */
			if (curr_tok == NONE || curr_tok == NUM ||
				curr_tok == SIN || curr_tok == COS || curr_tok == TAN)
			{
				error = INVALID_INPUT;
				return -1;
			}

			return res;
		}

		error = PARENTHESIS_MISSING;
		return -1;
	}
	/* если токен - название функции, то переходим
	   к следующему правилу */
	else if (curr_tok == SIN || curr_tok == COS || curr_tok == TAN)
		return trigFunc();
	else if (curr_tok == NONE)
	{
		error = INVALID_INPUT;
		return -1;
	}
	else
	{
		error = OPERAND_MISSING;
		return -1;
	}
}


double Calculator::trigFunc()
{
	/* сохраняем тип текущего токена
	   (название функции) для
	   дальнейших проверок */
	TokenType func_name = curr_tok;

	getTok();
	
	if (curr_tok == LP)
	{
		/* обрабатываем аргумент функции */
		double res = degToRad(additiveExpr());

		/* если в выражении в скобках
		   была найдена ошибка, то выходим из
		   фукнции */
		if (error == INVALID_INPUT)
			return -1;
		
		/* если в скобках пусто (отсутствует операнд),
		   то это ошибка — "у функции нет аргумента" */
		if (error == OPERAND_MISSING)
		{
			error = PARAMETER_MISSING;
			return -1;
		}

		if (curr_tok == RP)
		{
			getTok(); 

			/* если сразу после закрывающей скобки
			   идет число, функция или
			   неопознанный токен, то это
			   некорректынй ввод */
			if (curr_tok == NONE || curr_tok == NUM ||
				curr_tok == SIN || curr_tok == COS || curr_tok == TAN)
			{
				error = INVALID_INPUT;
				return -1;
			}

			if (func_name == SIN)
				return sin(res);
			if (func_name == COS)
				return cos(res);
			else
				return tan(res);
		}
	}

	error = PARENTHESIS_MISSING;
	return -1;
}


double Calculator::degToRad(double val)
{
	return (val * PI) / 180;
}


double Calculator::calculate(std::string expr)
{
	expression = expr;

	return additiveExpr();
}