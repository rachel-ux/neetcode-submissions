
class MinStack {

    Deque<Integer> stack;
    Stack<Integer> minStack;

    public MinStack() {
        this.stack = new ArrayDeque<>();
        this.minStack = new Stack<>();
    }

    public void push(int val) {
        stack.push(val);

        if (minStack.empty()) {
            minStack.push(val);
        } else {
            int current_min = Math.min(val, minStack.peek());
            minStack.push(current_min);
        }
    }

    public void pop() {
        stack.pop();
        minStack.pop();
    }

    public int top() {
        return stack.peek();
    }

    public int getMin() {
        return minStack.peek();
    }
}