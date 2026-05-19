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
