package com.deltax;

import java.util.*;
import java.util.regex.*;

public class RomanToInt {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
    	String roman = sc.next();
        String pattern = "^M{0,3}(C[MD]|D?C{0,3})"
            + "(X[CL]|L?X{0,3})(I[VX]|V?I{0,3})$";
        if (!Pattern.matches(pattern, roman)) {
            System.out.println("Invalid");
            return;
        }
        System.out.println(romanToNum(roman));
        sc.close();
    }

    static int romanToNum(String roman) {
        Map<Character, Integer> map = Map.of(
            'I', 1, 'V', 5, 'X', 10, 'L', 50, 'C', 100, 'D', 500, 'M', 1000
        );
        Stack<Integer> stack = new Stack<>();
        for (char c : roman.toCharArray()) stack.push(map.get(c));
        int result = 0;
        while (stack.size() > 1) {
            int top = stack.pop();
            int next = stack.peek();
            if (top > next) result += top;
            else result -= top;
        }
        if (!stack.isEmpty()) result += stack.pop();
        return result;
    }
}

