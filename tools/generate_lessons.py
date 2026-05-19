from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def slug(text):
    return re.sub(r"[^a-z0-9]+", "_", text.lower()).strip("_")


lessons = []


def add(section, no, title, topic, code):
    lessons.append(
        {
            "section": section,
            "no": no,
            "title": title,
            "topic": topic,
            "code": code.strip() + "\n",
        }
    )


add("01_temel_kombinasyonel", 1, "and gate", "assign ve bit operatoru", r'''
// 001 - AND gate
// Calistirma: iverilog -o sim 001_and_gate.v && vvp sim

module and_gate(
    input wire a,
    input wire b,
    output wire y
);
    assign y = a & b;
endmodule

module tb_and_gate;
    reg a, b;
    wire y;

    and_gate dut(.a(a), .b(b), .y(y));

    initial begin
        $display("a b | y");
        for (integer i = 0; i < 4; i = i + 1) begin
            {a, b} = i[1:0];
            #1 $display("%b %b | %b", a, b, y);
        end
    end
endmodule
''')

add("01_temel_kombinasyonel", 2, "or gate", "OR kapisi", r'''
module or_gate(
    input wire a,
    input wire b,
    output wire y
);
    assign y = a | b;
endmodule

module tb_or_gate;
    reg a, b;
    wire y;

    or_gate dut(.a(a), .b(b), .y(y));

    initial begin
        $display("a b | y");
        for (integer i = 0; i < 4; i = i + 1) begin
            {a, b} = i[1:0];
            #1 $display("%b %b | %b", a, b, y);
        end
    end
endmodule
''')

add("01_temel_kombinasyonel", 3, "not gate", "NOT kapisi", r'''
module not_gate(
    input wire a,
    output wire y
);
    assign y = ~a;
endmodule

module tb_not_gate;
    reg a;
    wire y;

    not_gate dut(.a(a), .y(y));

    initial begin
        a = 0; #1 $display("a=%b y=%b", a, y);
        a = 1; #1 $display("a=%b y=%b", a, y);
    end
endmodule
''')

add("01_temel_kombinasyonel", 4, "xor gate", "XOR kapisi", r'''
module xor_gate(
    input wire a,
    input wire b,
    output wire y
);
    assign y = a ^ b;
endmodule

module tb_xor_gate;
    reg a, b;
    wire y;

    xor_gate dut(.a(a), .b(b), .y(y));

    initial begin
        $display("a b | y");
        for (integer i = 0; i < 4; i = i + 1) begin
            {a, b} = i[1:0];
            #1 $display("%b %b | %b", a, b, y);
        end
    end
endmodule
''')

add("01_temel_kombinasyonel", 5, "half adder", "yarim toplayici", r'''
module half_adder(
    input wire a,
    input wire b,
    output wire sum,
    output wire carry
);
    assign sum = a ^ b;
    assign carry = a & b;
endmodule

module tb_half_adder;
    reg a, b;
    wire sum, carry;

    half_adder dut(.a(a), .b(b), .sum(sum), .carry(carry));

    initial begin
        $display("a b | sum carry");
        for (integer i = 0; i < 4; i = i + 1) begin
            {a, b} = i[1:0];
            #1 $display("%b %b |  %b    %b", a, b, sum, carry);
        end
    end
endmodule
''')

add("01_temel_kombinasyonel", 6, "full adder", "tam toplayici", r'''
module full_adder(
    input wire a,
    input wire b,
    input wire cin,
    output wire sum,
    output wire cout
);
    assign {cout, sum} = a + b + cin;
endmodule

module tb_full_adder;
    reg a, b, cin;
    wire sum, cout;

    full_adder dut(.a(a), .b(b), .cin(cin), .sum(sum), .cout(cout));

    initial begin
        $display("a b cin | cout sum");
        for (integer i = 0; i < 8; i = i + 1) begin
            {a, b, cin} = i[2:0];
            #1 $display("%b %b  %b  |  %b    %b", a, b, cin, cout, sum);
        end
    end
endmodule
''')

add("01_temel_kombinasyonel", 7, "mux 2 to 1", "secici devre", r'''
module mux2(
    input wire a,
    input wire b,
    input wire sel,
    output wire y
);
    assign y = sel ? b : a;
endmodule

module tb_mux2;
    reg a, b, sel;
    wire y;

    mux2 dut(.a(a), .b(b), .sel(sel), .y(y));

    initial begin
        a = 0; b = 1;
        sel = 0; #1 $display("sel=%b y=%b", sel, y);
        sel = 1; #1 $display("sel=%b y=%b", sel, y);
    end
endmodule
''')

add("01_temel_kombinasyonel", 8, "mux 4 to 1", "case ile secici", r'''
module mux4(
    input wire [3:0] d,
    input wire [1:0] sel,
    output reg y
);
    always @(*) begin
        case (sel)
            2'b00: y = d[0];
            2'b01: y = d[1];
            2'b10: y = d[2];
            default: y = d[3];
        endcase
    end
endmodule

module tb_mux4;
    reg [3:0] d;
    reg [1:0] sel;
    wire y;

    mux4 dut(.d(d), .sel(sel), .y(y));

    initial begin
        d = 4'b1010;
        for (integer i = 0; i < 4; i = i + 1) begin
            sel = i[1:0];
            #1 $display("sel=%b y=%b", sel, y);
        end
    end
endmodule
''')

add("01_temel_kombinasyonel", 9, "decoder 2 to 4", "decoder mantigi", r'''
module decoder2x4(
    input wire [1:0] a,
    output reg [3:0] y
);
    always @(*) begin
        y = 4'b0000;
        y[a] = 1'b1;
    end
endmodule

module tb_decoder2x4;
    reg [1:0] a;
    wire [3:0] y;

    decoder2x4 dut(.a(a), .y(y));

    initial begin
        for (integer i = 0; i < 4; i = i + 1) begin
            a = i[1:0];
            #1 $display("a=%b y=%b", a, y);
        end
    end
endmodule
''')

add("01_temel_kombinasyonel", 10, "encoder 4 to 2", "encoder mantigi", r'''
module encoder4x2(
    input wire [3:0] y,
    output reg [1:0] a,
    output reg valid
);
    always @(*) begin
        valid = 1'b1;
        case (y)
            4'b0001: a = 2'd0;
            4'b0010: a = 2'd1;
            4'b0100: a = 2'd2;
            4'b1000: a = 2'd3;
            default: begin
                a = 2'd0;
                valid = 1'b0;
            end
        endcase
    end
endmodule

module tb_encoder4x2;
    reg [3:0] y;
    wire [1:0] a;
    wire valid;

    encoder4x2 dut(.y(y), .a(a), .valid(valid));

    initial begin
        y = 4'b0001; #1 $display("y=%b a=%d valid=%b", y, a, valid);
        y = 4'b0100; #1 $display("y=%b a=%d valid=%b", y, a, valid);
        y = 4'b0110; #1 $display("y=%b a=%d valid=%b", y, a, valid);
    end
endmodule
''')

add("01_temel_kombinasyonel", 11, "comparator", "karsilastirici", r'''
module comparator4(
    input wire [3:0] a,
    input wire [3:0] b,
    output wire eq,
    output wire gt,
    output wire lt
);
    assign eq = (a == b);
    assign gt = (a > b);
    assign lt = (a < b);
endmodule

module tb_comparator4;
    reg [3:0] a, b;
    wire eq, gt, lt;

    comparator4 dut(.a(a), .b(b), .eq(eq), .gt(gt), .lt(lt));

    initial begin
        a = 4; b = 4; #1 $display("eq=%b gt=%b lt=%b", eq, gt, lt);
        a = 7; b = 3; #1 $display("eq=%b gt=%b lt=%b", eq, gt, lt);
        a = 2; b = 9; #1 $display("eq=%b gt=%b lt=%b", eq, gt, lt);
    end
endmodule
''')

add("01_temel_kombinasyonel", 12, "simple alu", "aritmetik mantik birimi", r'''
module simple_alu(
    input wire [7:0] a,
    input wire [7:0] b,
    input wire [2:0] op,
    output reg [7:0] y
);
    always @(*) begin
        case (op)
            3'b000: y = a + b;
            3'b001: y = a - b;
            3'b010: y = a & b;
            3'b011: y = a | b;
            3'b100: y = a ^ b;
            default: y = 8'd0;
        endcase
    end
endmodule

module tb_simple_alu;
    reg [7:0] a, b;
    reg [2:0] op;
    wire [7:0] y;

    simple_alu dut(.a(a), .b(b), .op(op), .y(y));

    initial begin
        a = 8'd12; b = 8'd5;
        for (integer i = 0; i < 5; i = i + 1) begin
            op = i[2:0];
            #1 $display("op=%b y=%d", op, y);
        end
    end
endmodule
''')

add("01_temel_kombinasyonel", 13, "priority encoder", "oncelikli encoder", r'''
module priority_encoder8(
    input wire [7:0] req,
    output reg [2:0] code,
    output reg valid
);
    always @(*) begin
        valid = 1'b1;
        casex (req)
            8'b1xxxxxxx: code = 3'd7;
            8'b01xxxxxx: code = 3'd6;
            8'b001xxxxx: code = 3'd5;
            8'b0001xxxx: code = 3'd4;
            8'b00001xxx: code = 3'd3;
            8'b000001xx: code = 3'd2;
            8'b0000001x: code = 3'd1;
            8'b00000001: code = 3'd0;
            default: begin
                code = 3'd0;
                valid = 1'b0;
            end
        endcase
    end
endmodule

module tb_priority_encoder8;
    reg [7:0] req;
    wire [2:0] code;
    wire valid;

    priority_encoder8 dut(.req(req), .code(code), .valid(valid));

    initial begin
        req = 8'b00010010; #1 $display("code=%d valid=%b", code, valid);
        req = 8'b00000000; #1 $display("code=%d valid=%b", code, valid);
    end
endmodule
''')

add("01_temel_kombinasyonel", 14, "barrel shifter", "kaydirma islemleri", r'''
module barrel_shifter8(
    input wire [7:0] data,
    input wire [2:0] amount,
    input wire dir,
    output wire [7:0] y
);
    assign y = dir ? (data >> amount) : (data << amount);
endmodule

module tb_barrel_shifter8;
    reg [7:0] data;
    reg [2:0] amount;
    reg dir;
    wire [7:0] y;

    barrel_shifter8 dut(.data(data), .amount(amount), .dir(dir), .y(y));

    initial begin
        data = 8'b0001_1010;
        amount = 3'd2; dir = 0; #1 $display("left  = %b", y);
        amount = 3'd2; dir = 1; #1 $display("right = %b", y);
    end
endmodule
''')

add("01_temel_kombinasyonel", 15, "population count", "bit sayma", r'''
module popcount8(
    input wire [7:0] data,
    output reg [3:0] count
);
    integer i;

    always @(*) begin
        count = 4'd0;
        for (i = 0; i < 8; i = i + 1) begin
            count = count + data[i];
        end
    end
endmodule

module tb_popcount8;
    reg [7:0] data;
    wire [3:0] count;

    popcount8 dut(.data(data), .count(count));

    initial begin
        data = 8'b1011_0001; #1 $display("count=%d", count);
        data = 8'b1111_1111; #1 $display("count=%d", count);
    end
endmodule
''')


add("02_sirali_devreler", 16, "d flip flop", "clock ve reset", r'''
module d_ff(
    input wire clk,
    input wire rst,
    input wire d,
    output reg q
);
    always @(posedge clk or posedge rst) begin
        if (rst) q <= 1'b0;
        else q <= d;
    end
endmodule

module tb_d_ff;
    reg clk = 0, rst = 1, d = 0;
    wire q;

    d_ff dut(.clk(clk), .rst(rst), .d(d), .q(q));

    always #5 clk = ~clk;

    initial begin
        $monitor("t=%0t rst=%b d=%b q=%b", $time, rst, d, q);
        #12 rst = 0;
        #8 d = 1;
        #10 d = 0;
        #10 d = 1;
        #15 $finish;
    end
endmodule
''')

add("02_sirali_devreler", 17, "register 8 bit", "enable sinyali", r'''
module register8(
    input wire clk,
    input wire rst,
    input wire en,
    input wire [7:0] d,
    output reg [7:0] q
);
    always @(posedge clk or posedge rst) begin
        if (rst) q <= 8'd0;
        else if (en) q <= d;
    end
endmodule

module tb_register8;
    reg clk = 0, rst = 1, en = 0;
    reg [7:0] d = 0;
    wire [7:0] q;

    register8 dut(.clk(clk), .rst(rst), .en(en), .d(d), .q(q));
    always #5 clk = ~clk;

    initial begin
        $monitor("t=%0t en=%b d=%d q=%d", $time, en, d, q);
        #10 rst = 0;
        #4 d = 8'd15; en = 1;
        #10 en = 0; d = 8'd99;
        #10 en = 1;
        #10 $finish;
    end
endmodule
''')

add("02_sirali_devreler", 18, "up counter", "artan sayac", r'''
module up_counter4(
    input wire clk,
    input wire rst,
    output reg [3:0] q
);
    always @(posedge clk or posedge rst) begin
        if (rst) q <= 4'd0;
        else q <= q + 4'd1;
    end
endmodule

module tb_up_counter4;
    reg clk = 0, rst = 1;
    wire [3:0] q;

    up_counter4 dut(.clk(clk), .rst(rst), .q(q));
    always #5 clk = ~clk;

    initial begin
        $monitor("t=%0t q=%d", $time, q);
        #12 rst = 0;
        #90 $finish;
    end
endmodule
''')

add("02_sirali_devreler", 19, "down counter", "azalan sayac", r'''
module down_counter4(
    input wire clk,
    input wire rst,
    output reg [3:0] q
);
    always @(posedge clk or posedge rst) begin
        if (rst) q <= 4'd15;
        else q <= q - 4'd1;
    end
endmodule

module tb_down_counter4;
    reg clk = 0, rst = 1;
    wire [3:0] q;

    down_counter4 dut(.clk(clk), .rst(rst), .q(q));
    always #5 clk = ~clk;

    initial begin
        $monitor("t=%0t q=%d", $time, q);
        #12 rst = 0;
        #80 $finish;
    end
endmodule
''')

add("02_sirali_devreler", 20, "mod n counter", "parametreli sayac", r'''
module mod_counter #(
    parameter N = 10,
    parameter WIDTH = 4
)(
    input wire clk,
    input wire rst,
    output reg [WIDTH-1:0] q
);
    always @(posedge clk or posedge rst) begin
        if (rst) q <= {WIDTH{1'b0}};
        else if (q == N - 1) q <= {WIDTH{1'b0}};
        else q <= q + 1'b1;
    end
endmodule

module tb_mod_counter;
    reg clk = 0, rst = 1;
    wire [3:0] q;

    mod_counter #(.N(6), .WIDTH(4)) dut(.clk(clk), .rst(rst), .q(q));
    always #5 clk = ~clk;

    initial begin
        $monitor("t=%0t q=%d", $time, q);
        #12 rst = 0;
        #80 $finish;
    end
endmodule
''')

add("02_sirali_devreler", 21, "shift register left", "kaydirma registeri", r'''
module shift_left8(
    input wire clk,
    input wire rst,
    input wire serial_in,
    output reg [7:0] q
);
    always @(posedge clk or posedge rst) begin
        if (rst) q <= 8'd0;
        else q <= {q[6:0], serial_in};
    end
endmodule

module tb_shift_left8;
    reg clk = 0, rst = 1, serial_in = 0;
    wire [7:0] q;

    shift_left8 dut(.clk(clk), .rst(rst), .serial_in(serial_in), .q(q));
    always #5 clk = ~clk;

    initial begin
        $monitor("t=%0t serial=%b q=%b", $time, serial_in, q);
        #12 rst = 0;
        repeat (8) begin
            #10 serial_in = ~serial_in;
        end
        #10 $finish;
    end
endmodule
''')

add("02_sirali_devreler", 22, "johnson counter", "ozel sayac", r'''
module johnson_counter4(
    input wire clk,
    input wire rst,
    output reg [3:0] q
);
    always @(posedge clk or posedge rst) begin
        if (rst) q <= 4'b0000;
        else q <= {~q[0], q[3:1]};
    end
endmodule

module tb_johnson_counter4;
    reg clk = 0, rst = 1;
    wire [3:0] q;

    johnson_counter4 dut(.clk(clk), .rst(rst), .q(q));
    always #5 clk = ~clk;

    initial begin
        $monitor("t=%0t q=%b", $time, q);
        #12 rst = 0;
        #90 $finish;
    end
endmodule
''')

add("02_sirali_devreler", 23, "clock divider", "frekans bolucu", r'''
module clock_divider #(
    parameter DIV = 4
)(
    input wire clk,
    input wire rst,
    output reg slow_clk
);
    integer count;

    always @(posedge clk or posedge rst) begin
        if (rst) begin
            count <= 0;
            slow_clk <= 1'b0;
        end else if (count == DIV - 1) begin
            count <= 0;
            slow_clk <= ~slow_clk;
        end else begin
            count <= count + 1;
        end
    end
endmodule

module tb_clock_divider;
    reg clk = 0, rst = 1;
    wire slow_clk;

    clock_divider #(.DIV(3)) dut(.clk(clk), .rst(rst), .slow_clk(slow_clk));
    always #2 clk = ~clk;

    initial begin
        $monitor("t=%0t slow=%b", $time, slow_clk);
        #5 rst = 0;
        #80 $finish;
    end
endmodule
''')

add("02_sirali_devreler", 24, "edge detector", "yukselen kenar yakalama", r'''
module rising_edge_detector(
    input wire clk,
    input wire rst,
    input wire sig,
    output wire pulse
);
    reg sig_d;

    always @(posedge clk or posedge rst) begin
        if (rst) sig_d <= 1'b0;
        else sig_d <= sig;
    end

    assign pulse = sig & ~sig_d;
endmodule

module tb_rising_edge_detector;
    reg clk = 0, rst = 1, sig = 0;
    wire pulse;

    rising_edge_detector dut(.clk(clk), .rst(rst), .sig(sig), .pulse(pulse));
    always #5 clk = ~clk;

    initial begin
        $monitor("t=%0t sig=%b pulse=%b", $time, sig, pulse);
        #12 rst = 0;
        #8 sig = 1;
        #20 sig = 0;
        #10 sig = 1;
        #20 $finish;
    end
endmodule
''')

add("02_sirali_devreler", 25, "pwm generator", "duty cycle uretme", r'''
module pwm8(
    input wire clk,
    input wire rst,
    input wire [7:0] duty,
    output reg pwm
);
    reg [7:0] count;

    always @(posedge clk or posedge rst) begin
        if (rst) begin
            count <= 8'd0;
            pwm <= 1'b0;
        end else begin
            count <= count + 8'd1;
            pwm <= (count < duty);
        end
    end
endmodule

module tb_pwm8;
    reg clk = 0, rst = 1;
    reg [7:0] duty = 8'd64;
    wire pwm;

    pwm8 dut(.clk(clk), .rst(rst), .duty(duty), .pwm(pwm));
    always #1 clk = ~clk;

    initial begin
        $monitor("t=%0t pwm=%b", $time, pwm);
        #3 rst = 0;
        #40 duty = 8'd192;
        #60 $finish;
    end
endmodule
''')


add("03_fsm", 26, "sequence detector 101", "FSM girisi", r'''
module seq_detector_101(
    input wire clk,
    input wire rst,
    input wire din,
    output reg found
);
    localparam S0 = 2'd0, S1 = 2'd1, S10 = 2'd2;
    reg [1:0] state, next_state;

    always @(*) begin
        found = 1'b0;
        case (state)
            S0: next_state = din ? S1 : S0;
            S1: next_state = din ? S1 : S10;
            S10: begin
                next_state = din ? S1 : S0;
                found = din;
            end
            default: next_state = S0;
        endcase
    end

    always @(posedge clk or posedge rst) begin
        if (rst) state <= S0;
        else state <= next_state;
    end
endmodule

module tb_seq_detector_101;
    reg clk = 0, rst = 1, din = 0;
    wire found;
    reg [7:0] data = 8'b1011_0101;

    seq_detector_101 dut(.clk(clk), .rst(rst), .din(din), .found(found));
    always #5 clk = ~clk;

    initial begin
        $monitor("t=%0t din=%b found=%b", $time, din, found);
        #12 rst = 0;
        for (integer i = 7; i >= 0; i = i - 1) begin
            din = data[i];
            #10;
        end
        $finish;
    end
endmodule
''')

add("03_fsm", 27, "traffic light", "durum makinesi", r'''
module traffic_light(
    input wire clk,
    input wire rst,
    output reg red,
    output reg yellow,
    output reg green
);
    localparam RED = 2'd0, GREEN = 2'd1, YELLOW = 2'd2;
    reg [1:0] state;
    reg [2:0] timer;

    always @(posedge clk or posedge rst) begin
        if (rst) begin
            state <= RED;
            timer <= 3'd0;
        end else begin
            timer <= timer + 3'd1;
            case (state)
                RED: if (timer == 3'd4) begin state <= GREEN; timer <= 0; end
                GREEN: if (timer == 3'd4) begin state <= YELLOW; timer <= 0; end
                YELLOW: if (timer == 3'd1) begin state <= RED; timer <= 0; end
            endcase
        end
    end

    always @(*) begin
        red = (state == RED);
        green = (state == GREEN);
        yellow = (state == YELLOW);
    end
endmodule

module tb_traffic_light;
    reg clk = 0, rst = 1;
    wire red, yellow, green;

    traffic_light dut(.clk(clk), .rst(rst), .red(red), .yellow(yellow), .green(green));
    always #5 clk = ~clk;

    initial begin
        $monitor("t=%0t R=%b Y=%b G=%b", $time, red, yellow, green);
        #12 rst = 0;
        #140 $finish;
    end
endmodule
''')

add("03_fsm", 28, "button debouncer", "buton titresimi filtreleme", r'''
module debouncer #(
    parameter COUNT_MAX = 4
)(
    input wire clk,
    input wire rst,
    input wire noisy,
    output reg clean
);
    reg last;
    integer count;

    always @(posedge clk or posedge rst) begin
        if (rst) begin
            clean <= 1'b0;
            last <= 1'b0;
            count <= 0;
        end else if (noisy == last) begin
            if (count < COUNT_MAX) count <= count + 1;
            else clean <= noisy;
        end else begin
            last <= noisy;
            count <= 0;
        end
    end
endmodule

module tb_debouncer;
    reg clk = 0, rst = 1, noisy = 0;
    wire clean;

    debouncer #(.COUNT_MAX(3)) dut(.clk(clk), .rst(rst), .noisy(noisy), .clean(clean));
    always #5 clk = ~clk;

    initial begin
        $monitor("t=%0t noisy=%b clean=%b", $time, noisy, clean);
        #12 rst = 0;
        #8 noisy = 1; #10 noisy = 0; #10 noisy = 1;
        #50 noisy = 0;
        #50 $finish;
    end
endmodule
''')

add("03_fsm", 29, "uart tx simple", "seri veri gonderme", r'''
module uart_tx_simple #(
    parameter CLKS_PER_BIT = 4
)(
    input wire clk,
    input wire rst,
    input wire start,
    input wire [7:0] data,
    output reg tx,
    output reg busy
);
    localparam IDLE = 2'd0, START = 2'd1, DATA = 2'd2, STOP = 2'd3;
    reg [1:0] state;
    reg [2:0] bit_index;
    integer clk_count;

    always @(posedge clk or posedge rst) begin
        if (rst) begin
            state <= IDLE;
            tx <= 1'b1;
            busy <= 1'b0;
            bit_index <= 0;
            clk_count <= 0;
        end else begin
            case (state)
                IDLE: begin
                    tx <= 1'b1;
                    busy <= 1'b0;
                    if (start) begin
                        state <= START;
                        busy <= 1'b1;
                        clk_count <= 0;
                    end
                end
                START: begin
                    tx <= 1'b0;
                    if (clk_count == CLKS_PER_BIT - 1) begin
                        clk_count <= 0;
                        bit_index <= 0;
                        state <= DATA;
                    end else clk_count <= clk_count + 1;
                end
                DATA: begin
                    tx <= data[bit_index];
                    if (clk_count == CLKS_PER_BIT - 1) begin
                        clk_count <= 0;
                        if (bit_index == 7) state <= STOP;
                        else bit_index <= bit_index + 1;
                    end else clk_count <= clk_count + 1;
                end
                STOP: begin
                    tx <= 1'b1;
                    if (clk_count == CLKS_PER_BIT - 1) state <= IDLE;
                    else clk_count <= clk_count + 1;
                end
            endcase
        end
    end
endmodule

module tb_uart_tx_simple;
    reg clk = 0, rst = 1, start = 0;
    reg [7:0] data = 8'hA5;
    wire tx, busy;

    uart_tx_simple dut(.clk(clk), .rst(rst), .start(start), .data(data), .tx(tx), .busy(busy));
    always #1 clk = ~clk;

    initial begin
        $monitor("t=%0t tx=%b busy=%b", $time, tx, busy);
        #3 rst = 0;
        #4 start = 1;
        #2 start = 0;
        #120 $finish;
    end
endmodule
''')

add("03_fsm", 30, "spi master simple", "SPI mantigi", r'''
module spi_master_simple(
    input wire clk,
    input wire rst,
    input wire start,
    input wire [7:0] data,
    output reg sclk,
    output reg mosi,
    output reg cs,
    output reg done
);
    reg [3:0] bit_count;
    reg [7:0] shifter;
    reg active;

    always @(posedge clk or posedge rst) begin
        if (rst) begin
            sclk <= 0;
            mosi <= 0;
            cs <= 1;
            done <= 0;
            bit_count <= 0;
            shifter <= 0;
            active <= 0;
        end else begin
            done <= 0;
            if (start && !active) begin
                active <= 1;
                cs <= 0;
                shifter <= data;
                bit_count <= 8;
            end else if (active) begin
                sclk <= ~sclk;
                if (sclk == 0) begin
                    mosi <= shifter[7];
                    shifter <= {shifter[6:0], 1'b0};
                    bit_count <= bit_count - 1;
                    if (bit_count == 1) begin
                        active <= 0;
                        cs <= 1;
                        done <= 1;
                    end
                end
            end
        end
    end
endmodule

module tb_spi_master_simple;
    reg clk = 0, rst = 1, start = 0;
    wire sclk, mosi, cs, done;

    spi_master_simple dut(.clk(clk), .rst(rst), .start(start), .data(8'h3C),
                          .sclk(sclk), .mosi(mosi), .cs(cs), .done(done));
    always #2 clk = ~clk;

    initial begin
        $monitor("t=%0t cs=%b sclk=%b mosi=%b done=%b", $time, cs, sclk, mosi, done);
        #5 rst = 0;
        #5 start = 1;
        #4 start = 0;
        #100 $finish;
    end
endmodule
''')


add("04_bellek_veriyolu", 31, "single port ram", "RAM modelleme", r'''
module single_port_ram #(
    parameter ADDR_WIDTH = 4,
    parameter DATA_WIDTH = 8
)(
    input wire clk,
    input wire we,
    input wire [ADDR_WIDTH-1:0] addr,
    input wire [DATA_WIDTH-1:0] din,
    output reg [DATA_WIDTH-1:0] dout
);
    reg [DATA_WIDTH-1:0] mem [0:(1 << ADDR_WIDTH)-1];

    always @(posedge clk) begin
        if (we) mem[addr] <= din;
        dout <= mem[addr];
    end
endmodule

module tb_single_port_ram;
    reg clk = 0, we = 0;
    reg [3:0] addr = 0;
    reg [7:0] din = 0;
    wire [7:0] dout;

    single_port_ram dut(.clk(clk), .we(we), .addr(addr), .din(din), .dout(dout));
    always #5 clk = ~clk;

    initial begin
        addr = 4'd2; din = 8'hAB; we = 1; #10;
        we = 0; addr = 4'd2; #10;
        $display("dout=%h", dout);
        $finish;
    end
endmodule
''')

add("04_bellek_veriyolu", 32, "rom lookup", "ROM tablosu", r'''
module rom_lookup(
    input wire [3:0] addr,
    output reg [7:0] data
);
    always @(*) begin
        case (addr)
            4'd0: data = 8'h11;
            4'd1: data = 8'h22;
            4'd2: data = 8'h33;
            4'd3: data = 8'h44;
            default: data = 8'h00;
        endcase
    end
endmodule

module tb_rom_lookup;
    reg [3:0] addr;
    wire [7:0] data;

    rom_lookup dut(.addr(addr), .data(data));

    initial begin
        for (integer i = 0; i < 5; i = i + 1) begin
            addr = i[3:0];
            #1 $display("addr=%d data=%h", addr, data);
        end
    end
endmodule
''')

add("04_bellek_veriyolu", 33, "fifo simple", "kuyruk mantigi", r'''
module fifo_simple #(
    parameter DEPTH = 8,
    parameter WIDTH = 8
)(
    input wire clk,
    input wire rst,
    input wire wr_en,
    input wire rd_en,
    input wire [WIDTH-1:0] din,
    output reg [WIDTH-1:0] dout,
    output wire full,
    output wire empty
);
    reg [WIDTH-1:0] mem [0:DEPTH-1];
    reg [2:0] wr_ptr, rd_ptr;
    reg [3:0] count;

    assign full = (count == DEPTH);
    assign empty = (count == 0);

    always @(posedge clk or posedge rst) begin
        if (rst) begin
            wr_ptr <= 0;
            rd_ptr <= 0;
            count <= 0;
            dout <= 0;
        end else begin
            if (wr_en && !full) begin
                mem[wr_ptr] <= din;
                wr_ptr <= wr_ptr + 1'b1;
                count <= count + 1'b1;
            end
            if (rd_en && !empty) begin
                dout <= mem[rd_ptr];
                rd_ptr <= rd_ptr + 1'b1;
                count <= count - 1'b1;
            end
        end
    end
endmodule

module tb_fifo_simple;
    reg clk = 0, rst = 1, wr_en = 0, rd_en = 0;
    reg [7:0] din = 0;
    wire [7:0] dout;
    wire full, empty;

    fifo_simple dut(.clk(clk), .rst(rst), .wr_en(wr_en), .rd_en(rd_en),
                    .din(din), .dout(dout), .full(full), .empty(empty));
    always #5 clk = ~clk;

    initial begin
        $monitor("t=%0t din=%d dout=%d full=%b empty=%b", $time, din, dout, full, empty);
        #10 rst = 0;
        din = 8'd10; wr_en = 1; #10;
        din = 8'd20; #10;
        wr_en = 0; rd_en = 1; #20;
        $finish;
    end
endmodule
''')

add("04_bellek_veriyolu", 34, "wishbone like register", "basit register haritasi", r'''
module simple_register_bank(
    input wire clk,
    input wire rst,
    input wire we,
    input wire [1:0] addr,
    input wire [7:0] wdata,
    output reg [7:0] rdata
);
    reg [7:0] regs [0:3];

    always @(posedge clk or posedge rst) begin
        if (rst) begin
            regs[0] <= 0; regs[1] <= 0; regs[2] <= 0; regs[3] <= 0;
        end else if (we) begin
            regs[addr] <= wdata;
        end
    end

    always @(*) begin
        rdata = regs[addr];
    end
endmodule

module tb_simple_register_bank;
    reg clk = 0, rst = 1, we = 0;
    reg [1:0] addr = 0;
    reg [7:0] wdata = 0;
    wire [7:0] rdata;

    simple_register_bank dut(.clk(clk), .rst(rst), .we(we), .addr(addr), .wdata(wdata), .rdata(rdata));
    always #5 clk = ~clk;

    initial begin
        #10 rst = 0;
        addr = 2'd1; wdata = 8'h55; we = 1; #10;
        we = 0; #1 $display("rdata=%h", rdata);
        $finish;
    end
endmodule
''')

add("04_bellek_veriyolu", 35, "seven segment decoder", "display surme", r'''
module seven_segment_decoder(
    input wire [3:0] hex,
    output reg [6:0] seg
);
    always @(*) begin
        case (hex)
            4'h0: seg = 7'b1000000;
            4'h1: seg = 7'b1111001;
            4'h2: seg = 7'b0100100;
            4'h3: seg = 7'b0110000;
            4'h4: seg = 7'b0011001;
            4'h5: seg = 7'b0010010;
            4'h6: seg = 7'b0000010;
            4'h7: seg = 7'b1111000;
            4'h8: seg = 7'b0000000;
            4'h9: seg = 7'b0010000;
            default: seg = 7'b1111111;
        endcase
    end
endmodule

module tb_seven_segment_decoder;
    reg [3:0] hex;
    wire [6:0] seg;

    seven_segment_decoder dut(.hex(hex), .seg(seg));

    initial begin
        for (integer i = 0; i < 10; i = i + 1) begin
            hex = i[3:0];
            #1 $display("hex=%h seg=%b", hex, seg);
        end
    end
endmodule
''')


add("05_mini_projeler", 36, "vga sync 640x480", "goruntu zamanlama", r'''
module vga_sync_640x480(
    input wire clk,
    input wire rst,
    output reg hsync,
    output reg vsync,
    output wire visible,
    output reg [9:0] x,
    output reg [9:0] y
);
    localparam H_VISIBLE = 640, H_FRONT = 16, H_SYNC = 96, H_BACK = 48, H_TOTAL = 800;
    localparam V_VISIBLE = 480, V_FRONT = 10, V_SYNC = 2, V_BACK = 33, V_TOTAL = 525;

    assign visible = (x < H_VISIBLE) && (y < V_VISIBLE);

    always @(posedge clk or posedge rst) begin
        if (rst) begin
            x <= 0;
            y <= 0;
            hsync <= 1;
            vsync <= 1;
        end else begin
            if (x == H_TOTAL - 1) begin
                x <= 0;
                if (y == V_TOTAL - 1) y <= 0;
                else y <= y + 1;
            end else begin
                x <= x + 1;
            end

            hsync <= ~((x >= H_VISIBLE + H_FRONT) && (x < H_VISIBLE + H_FRONT + H_SYNC));
            vsync <= ~((y >= V_VISIBLE + V_FRONT) && (y < V_VISIBLE + V_FRONT + V_SYNC));
        end
    end
endmodule

module tb_vga_sync_640x480;
    reg clk = 0, rst = 1;
    wire hsync, vsync, visible;
    wire [9:0] x, y;

    vga_sync_640x480 dut(.clk(clk), .rst(rst), .hsync(hsync), .vsync(vsync), .visible(visible), .x(x), .y(y));
    always #1 clk = ~clk;

    initial begin
        #3 rst = 0;
        #2000 $display("x=%d y=%d visible=%b", x, y, visible);
        $finish;
    end
endmodule
''')

add("05_mini_projeler", 37, "reaction timer core", "oyun cekirdegi", r'''
module reaction_timer_core(
    input wire clk,
    input wire rst,
    input wire start,
    input wire press,
    output reg running,
    output reg done,
    output reg [15:0] ticks
);
    always @(posedge clk or posedge rst) begin
        if (rst) begin
            running <= 0;
            done <= 0;
            ticks <= 0;
        end else begin
            if (start) begin
                running <= 1;
                done <= 0;
                ticks <= 0;
            end else if (running && !press) begin
                ticks <= ticks + 1;
            end else if (running && press) begin
                running <= 0;
                done <= 1;
            end
        end
    end
endmodule

module tb_reaction_timer_core;
    reg clk = 0, rst = 1, start = 0, press = 0;
    wire running, done;
    wire [15:0] ticks;

    reaction_timer_core dut(.clk(clk), .rst(rst), .start(start), .press(press),
                            .running(running), .done(done), .ticks(ticks));
    always #5 clk = ~clk;

    initial begin
        $monitor("t=%0t running=%b done=%b ticks=%d", $time, running, done, ticks);
        #10 rst = 0;
        #10 start = 1;
        #10 start = 0;
        #60 press = 1;
        #10 $finish;
    end
endmodule
''')

add("05_mini_projeler", 38, "stopwatch", "sayac tabanli kronometre", r'''
module stopwatch(
    input wire clk,
    input wire rst,
    input wire run,
    output reg [15:0] value
);
    always @(posedge clk or posedge rst) begin
        if (rst) value <= 16'd0;
        else if (run) value <= value + 16'd1;
    end
endmodule

module tb_stopwatch;
    reg clk = 0, rst = 1, run = 0;
    wire [15:0] value;

    stopwatch dut(.clk(clk), .rst(rst), .run(run), .value(value));
    always #5 clk = ~clk;

    initial begin
        $monitor("t=%0t value=%d", $time, value);
        #10 rst = 0; run = 1;
        #50 run = 0;
        #30 run = 1;
        #30 $finish;
    end
endmodule
''')

add("05_mini_projeler", 39, "simple cpu alu control", "islem kodu cozme", r'''
module cpu_alu_control(
    input wire [2:0] opcode,
    output reg reg_write,
    output reg mem_write,
    output reg [2:0] alu_op
);
    always @(*) begin
        reg_write = 0;
        mem_write = 0;
        alu_op = 3'b000;

        case (opcode)
            3'b000: begin reg_write = 1; alu_op = 3'b000; end // ADD
            3'b001: begin reg_write = 1; alu_op = 3'b001; end // SUB
            3'b010: begin reg_write = 1; alu_op = 3'b010; end // AND
            3'b011: begin reg_write = 1; alu_op = 3'b011; end // OR
            3'b100: begin mem_write = 1; alu_op = 3'b000; end // STORE
            default: begin reg_write = 0; mem_write = 0; alu_op = 3'b000; end
        endcase
    end
endmodule

module tb_cpu_alu_control;
    reg [2:0] opcode;
    wire reg_write, mem_write;
    wire [2:0] alu_op;

    cpu_alu_control dut(.opcode(opcode), .reg_write(reg_write), .mem_write(mem_write), .alu_op(alu_op));

    initial begin
        for (integer i = 0; i < 6; i = i + 1) begin
            opcode = i[2:0];
            #1 $display("op=%b rw=%b mw=%b alu=%b", opcode, reg_write, mem_write, alu_op);
        end
    end
endmodule
''')

add("05_mini_projeler", 40, "tiny accumulator cpu", "kucuk islemci fikri", r'''
module tiny_accumulator_cpu(
    input wire clk,
    input wire rst,
    input wire [7:0] instruction,
    output reg [7:0] acc
);
    wire [1:0] opcode = instruction[7:6];
    wire [5:0] imm = instruction[5:0];

    always @(posedge clk or posedge rst) begin
        if (rst) acc <= 8'd0;
        else begin
            case (opcode)
                2'b00: acc <= acc + {2'b00, imm};
                2'b01: acc <= acc - {2'b00, imm};
                2'b10: acc <= acc & {2'b00, imm};
                2'b11: acc <= {2'b00, imm};
            endcase
        end
    end
endmodule

module tb_tiny_accumulator_cpu;
    reg clk = 0, rst = 1;
    reg [7:0] instruction = 0;
    wire [7:0] acc;

    tiny_accumulator_cpu dut(.clk(clk), .rst(rst), .instruction(instruction), .acc(acc));
    always #5 clk = ~clk;

    initial begin
        $monitor("t=%0t instr=%b acc=%d", $time, instruction, acc);
        #10 rst = 0;
        instruction = 8'b11_001010; #10; // LOAD 10
        instruction = 8'b00_000101; #10; // ADD 5
        instruction = 8'b01_000011; #10; // SUB 3
        $finish;
    end
endmodule
''')


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def main():
    for item in lessons:
        file_name = f"{item['no']:03d}_{slug(item['title'])}.v"
        write(ROOT / item["section"] / file_name, item["code"])

    readme = [
        "# Verilog Temel Ogrenme",
        "",
        "Bu repo Verilog'a yeni baslayan biri icin sirali bir calisma arshividir.",
        "Dosya numaralarini takip ederek kombinasyonel devrelerden sirali devrelere, FSM'e, bellek konularina ve mini projelere ilerleyebilirsin.",
        "",
        "## Klasorler",
        "",
        "- `01_temel_kombinasyonel/`: gate, toplayici, mux, decoder, ALU gibi temel devreler",
        "- `02_sirali_devreler/`: clock, reset, flip-flop, register, sayac ve PWM",
        "- `03_fsm/`: finite state machine, trafik lambasi, debouncer, UART/SPI fikirleri",
        "- `04_bellek_veriyolu/`: RAM, ROM, FIFO, register bank ve seven segment",
        "- `05_mini_projeler/`: VGA sync, reaction timer, stopwatch ve kucuk CPU parcalari",
        "",
        "## Nasil Calistirilir?",
        "",
        "Icarus Verilog kuruluysa tek dosya calistirma:",
        "",
        "```sh",
        "iverilog -o sim 01_temel_kombinasyonel/001_and_gate.v",
        "vvp sim",
        "```",
        "",
        "PowerShell ile tum dersleri derleme:",
        "",
        "```powershell",
        "./scripts/run_all.ps1",
        "```",
        "",
        "GTKWave ile dalga formu gormek istersen testbench dosyalarina `$dumpfile` ve `$dumpvars` ekleyebilirsin.",
        "",
        "## Ogrenme Sirasi",
        "",
        "| No | Klasor | Ders | Konu |",
        "| --- | --- | --- | --- |",
    ]
    for item in lessons:
        readme.append(f"| {item['no']:03d} | `{item['section']}` | {item['title']} | {item['topic']} |")
    write(ROOT / "README.md", "\n".join(readme) + "\n")

    gitignore = "\n".join([
        "sim",
        "sim.exe",
        "*.vcd",
        "*.out",
        "*.pyc",
        "__pycache__/",
        "build/",
        ".idea/",
        "",
    ])
    write(ROOT / ".gitignore", gitignore)

    run_all = r'''
$ErrorActionPreference = "Stop"

$Root = Split-Path -Parent $PSScriptRoot
$Build = Join-Path $Root "build"
New-Item -ItemType Directory -Force -Path $Build | Out-Null

$files = Get-ChildItem -Path $Root -Recurse -Filter *.v | Where-Object { $_.FullName -notlike "*\build\*" }

foreach ($file in $files) {
    $out = Join-Path $Build ($file.BaseName + ".out")
    iverilog -g2012 -o $out $file.FullName
    Write-Host "OK $($file.Name)"
}

Write-Host "Derlenen Verilog dosyasi: $($files.Count)"
'''.strip() + "\n"
    write(ROOT / "scripts" / "run_all.ps1", run_all)

    notes = [
        "# Calisma Notlari",
        "",
        "1. Ilk 15 dosyada `assign`, `always @(*)`, `case`, bit secme ve bus mantigi var.",
        "2. 16-25 arasi clock ve reset mantigini oturtur.",
        "3. 26-30 arasi FSM ve protokol dusuncesine giris yapar.",
        "4. 31-35 arasi FPGA projelerinde sik kullanilan bellek ve display bloklaridir.",
        "5. 36-40 arasi mini proje cekirdekleridir; bunlar kart uzerinde gelistirilebilir.",
        "",
        "Not: Dosyalar egitim icindir. Gercek FPGA kartinda pin atamalari, clock frekansi ve constraint dosyalari karta gore eklenmelidir.",
        "",
    ]
    write(ROOT / "NOTLAR.md", "\n".join(notes))

    print(f"{len(lessons)} Verilog ders dosyasi olusturuldu.")


if __name__ == "__main__":
    main()
