#pragma once

#include <iostream>
#include <string>
#include <memory.h>
#include <math.h>

#define PI 3.14159265359

class Calculator
{
	std::string expression;

	/* типы токена */
	enum TokenType
	{
		SIN, COS, TAN, NUM, END,
		LP = '(', RP = ')',
		PLUS = '+', MIN = '-',
		MULT = '*', DIV = '/',
		EXP = '^',
		NONE
	};

	/* для хранения типа обрабатываемого токена */
	TokenType curr_tok;

	/* для хранения названия функции, содержащемся
	   в обрабатываемом токене */
	std::string name;

	/* для хранения числового значения, содержащемся
	   в обрабатываемом токене */
	double num;

	/* функция-член для правила <аддитивное выражение> */
	double additiveExpr();

	/* функция-член для правила <мультипликативное выражение> */
	double multExpr();

	/* функция-член для правила <степенное выражение> */
	double expExpr();

	/* функция-член для правила <операнд> */
	double operand();

	/* функция-член для правила <функция> */
	double trigFunc();

	/* преобразовывает градусы в радианы */
	double degToRad(double val);

	/* выполняет лексический анализ */
	void getTok();
public:
	/* типы ошибок */
	enum ErrorType
	{
		OK,
		PARENTHESIS_MISSING,
		OPERAND_MISSING,
		PARAMETER_MISSING,
		DIV_0,
		INVALID_INPUT,
		NEG_ROOT
	};

	ErrorType error;

	Calculator()
		: error{ Calculator::OK }, curr_tok{ NONE }, num{ 0 }, name{ "" } {};

	/* выводит значение выражения */
	double calculate(std::string expression);
};