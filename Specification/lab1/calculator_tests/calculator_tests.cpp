#include <gtest/gtest.h>
#include "calculator.h"

class CalculatorTest : public ::testing::Test {
protected:
	Calculator calc;
};

TEST_F(CalculatorTest, BasicAddition)
{
	double result = calc.calculate("1+2");
	EXPECT_EQ(calc.error, Calculator::OK);
	EXPECT_DOUBLE_EQ(result, 3.0);
}

TEST_F(CalculatorTest, OperatorPrecedence)
{
	double result = calc.calculate("2+3*4");
	EXPECT_EQ(calc.error, Calculator::OK);
	EXPECT_DOUBLE_EQ(result, 14.0);
}

TEST_F(CalculatorTest, Parentheses)
{
	double result = calc.calculate("(2+3)*4");
	EXPECT_EQ(calc.error, Calculator::OK);
	EXPECT_DOUBLE_EQ(result, 20.0);
}

TEST_F(CalculatorTest, SinDegrees)
{
	double result = calc.calculate("sin(30)");
	EXPECT_EQ(calc.error, Calculator::OK);
	EXPECT_NEAR(result, 0.5, 1e-6);
}

TEST_F(CalculatorTest, MissingOperand)
{
	double result = calc.calculate("1/");
	EXPECT_EQ(calc.error, Calculator::OPERAND_MISSING);
}

TEST_F(CalculatorTest, DivisionByZero)
{
	double result = calc.calculate("1/0");
	EXPECT_EQ(calc.error, Calculator::DIV_0);
}

TEST_F(CalculatorTest, ParenthesisMissing) 
{
	calc.calculate("(1+2");
	EXPECT_EQ(calc.error, Calculator::PARENTHESIS_MISSING);
}

TEST_F(CalculatorTest, InvalidInput)
{
	calc.calculate("1a2");
	EXPECT_EQ(calc.error, Calculator::INVALID_INPUT);
}