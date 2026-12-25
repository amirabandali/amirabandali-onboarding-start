[1mdiff --git a/test/test.py b/test/test.py[m
[1mindex 37d5945..5842113 100644[m
[1m--- a/test/test.py[m
[1m+++ b/test/test.py[m
[36m@@ -152,10 +152,91 @@[m [masync def test_spi(dut):[m
 @cocotb.test()[m
 async def test_pwm_freq(dut):[m
     # Write your test here[m
[32m+[m[32m    # Starting the clock[m[41m[m
[32m+[m[32m    clock = Clock(dut.clk, 100, units="ns")[m[41m[m
[32m+[m[32m    cocotb.start_soon(clock.start())[m[41m[m
[32m+[m[41m[m
[32m+[m[32m    dut.ena.value = 1[m[41m[m
[32m+[m[32m    dut.ui_in.value = ui_in_logicarray(1, 0, 0)[m[41m[m
[32m+[m[41m[m
[32m+[m[32m    dut.rst_n.value = 0[m[41m[m
[32m+[m[32m    await ClockCycles(dut.clk, 5)[m[41m[m
[32m+[m[41m[m
[32m+[m[32m    dut.rst_n.value = 1[m[41m[m
[32m+[m[32m    await ClockCycles(dut.clk, 5)[m[41m[m
[32m+[m[41m[m
[32m+[m[32m    await send_spi_transaction(dut, 1, 0x00, 0x02)[m[41m[m
[32m+[m[32m    await send_spi_transaction(dut, 1, 0x02, 0x02)[m[41m[m
[32m+[m[32m    await send_spi_transaction(dut, 1, 0x04, 0x80)[m[41m[m
[32m+[m[41m[m
[32m+[m[32m    while (int(dut.uo_out.value) & 0x02) != 0:[m[41m[m
[32m+[m[32m        await ClockCycles(dut.clk, 1)[m[41m[m
[32m+[m[41m[m
[32m+[m[32m    while (int(dut.uo_out.value) & 0x02) == 0:[m[41m[m
[32m+[m[32m        await ClockCycles(dut.clk, 1)[m[41m[m
[32m+[m[41m[m
[32m+[m[32m    t1 = cocotb.utils.get_sim_time(units="ns")[m[41m[m
[32m+[m[41m[m
[32m+[m[32m    while (int(dut.uo_out.value) & 0x02) != 0:[m[41m[m
[32m+[m[32m        await ClockCycles(dut.clk, 1)[m[41m[m
[32m+[m[41m[m
[32m+[m[32m    while (int(dut.uo_out.value) & 0x02) == 0:[m[41m[m
[32m+[m[32m        await ClockCycles(dut.clk, 1)[m[41m[m
[32m+[m[41m[m
[32m+[m[32m    t2 = cocotb.utils.get_sim_time(units="ns")[m[41m[m
[32m+[m[41m[m
[32m+[m[32m    period = t2 - t1[m[41m[m
[32m+[m[32m    frequency = 1e9 / period[m[41m[m
[32m+[m[41m[m
[32m+[m[32m    #expected frequency + tolerance accounted[m[41m[m
[32m+[m[32m    assert 2970 <= frequency <= 3030[m[41m[m
[32m+[m[41m[m
     dut._log.info("PWM Frequency test completed successfully")[m
 [m
 [m
 @cocotb.test()[m
 async def test_pwm_duty(dut):[m
     # Write your test here[m
[32m+[m[32m    # Starting the clock[m[41m[m
[32m+[m[32m    clock = Clock(dut.clk, 100, units="ns")[m[41m[m
[32m+[m[32m    cocotb.start_soon(clock.start())[m[41m[m
[32m+[m[41m[m
[32m+[m[32m    dut.ena.value = 1[m[41m[m
[32m+[m[32m    dut.ui_in.value = ui_in_logicarray(1, 0, 0)[m[41m[m
[32m+[m[41m[m
[32m+[m[32m    dut.rst_n.value = 0[m[41m[m
[32m+[m[32m    await ClockCycles(dut.clk, 5)[m[41m[m
[32m+[m[41m[m
[32m+[m[32m    dut.rst_n.value = 1[m[41m[m
[32m+[m[32m    await ClockCycles(dut.clk, 5)[m[41m[m
[32m+[m[41m[m
[32m+[m[32m    await send_spi_transaction(dut, 1, 0x00, 0x02)[m[41m[m
[32m+[m[32m    await send_spi_transaction(dut, 1, 0x02, 0x02)[m[41m[m
[32m+[m[32m    await send_spi_transaction(dut, 1, 0x04, 0x80)[m[41m[m
[32m+[m[41m[m
[32m+[m[32m    while (int(dut.uo_out.value) & 0x02) == 0:[m[41m[m
[32m+[m[32m        await ClockCycles(dut.clk, 1)[m[41m[m
[32m+[m[32m        #bit 1 is high now[m[41m[m
[32m+[m[41m[m
[32m+[m[32m    t_rising = cocotb.utils.get_sim_time(units="ns")[m[41m[m
[32m+[m[41m[m
[32m+[m[32m    while (int(dut.uo_out.value) & 0x02) != 0:[m[41m[m
[32m+[m[32m        await ClockCycles(dut.clk, 1)[m[41m[m
[32m+[m[32m        #bit 1 is low now[m[41m[m
[32m+[m[41m[m
[32m+[m[32m    t_falling = cocotb.utils.get_sim_time(units="ns")[m[41m[m
[32m+[m[41m[m
[32m+[m[32m    while (int(dut.uo_out.value) & 0x02) == 0:[m[41m[m
[32m+[m[32m        await ClockCycles(dut.clk, 1)[m[41m[m
[32m+[m[32m        #bit 1 is high again[m[41m[m
[32m+[m[41m[m
[32m+[m[32m    t_rising2 = cocotb.utils.get_sim_time(units="ns")[m[41m[m
[32m+[m[41m[m
[32m+[m[32m    # Calculate duty cycle[m[41m[m
[32m+[m[32m    high_time = t_falling - t_rising[m[41m[m
[32m+[m[32m    period = t_rising2 - t_rising[m[41m[m
[32m+[m[32m    duty_cycle = (high_time / period) * 100[m[41m[m
[32m+[m[41m[m
[32m+[m[32m    assert 49 <= duty_cycle <= 51[m[41m[m
[32m+[m[41m[m
     dut._log.info("PWM Duty Cycle test completed successfully")[m
