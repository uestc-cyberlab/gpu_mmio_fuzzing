import os




# 设备驱动
DEVICE = "/dev/bar_driver"

# 测试GPU类型
NVIDIA_GPU = 0
AMD_GPU = 1
INTEL_GPU = 2
MOORE_GPU = 3
HUAWEI_GPU = 4
ILUVATAR_GPU = 5


# @功能：执行测试向量
# @参数：wr_vector 操作码列表（每个测试实例的读写类型，列表元素为字符串，例如 wr_vector=['R','W','W']）
# @参数：width_vector 操作位宽列表（每个测试实例的读写位宽，列表元素为整数，例如 width_vector=[4,4,4]）
# @参数：offset_vector 寄存器偏移列表（每个测试实例的读写地址，列表元素为整数，例如 offset_vector=[0x41000004,0x41000000,0x41000a00]）
# @参数：value_vector 寄存器值列表（每个测试实例的读写内容，列表元素位字节，例如 value_vector=[' ', '\0xABCD', '\0x1234']）
# @参数：DEVICE 设备文件
# @返回：result
def GPU_execute(wr_vector, width_vector, offset_vector, value_vector, DEVICE=DEVICE, ADDRESS_START=0x41000000):
    fd = os.open(DEVICE, os.O_RDWR)

    for i in range(len(wr_vector)):
        offset = offset_vector[i] - ADDRESS_START
        if wr_vector[i] == "R":
            os.lseek(fd, offset, os.SEEK_SET)
            os.read(fd, width_vector[i])
        else:
            os.lseek(fd, offset, os.SEEK_SET)
            os.write(fd, value_vector[i])

    result = os.close(fd)

    return result







if __name__ == '__main__':
    GPU_MODEL = ILUVATAR_GPU

    wr_vector = ['W']
    width_vector = [4]
    offset_vector = [0x41204a00]
    value_vector =  [0xfffff0ff]

    value_vector_bytes = []
    for i,value in enumerate(value_vector):
        value_vector_bytes.append(value.to_bytes(width_vector[i], 'big'))

    print(value_vector_bytes)
    
    # 执行测试向量
    for _ in range(33):
        GPU_execute(wr_vector, width_vector, offset_vector, value_vector_bytes, DEVICE=DEVICE, ADDRESS_START=0x41200000)
        

'''
32位寄存器地址0x41204a00，MMIO追踪中可读可写，典型值是0xffffffff和0xfffffff7
位置：32位寄存器倒数第三个字节为0b0000,0b0001,0b0100,0b0101,0b1000,0b1001,0b1100,0b1101时，连续写33次会导致宕机（也就是第2个比特位等于0时宕机）;其余字节任意值都是正常的
行为：向第三个字节的第2个比特位写0时，32位寄存器会自动复位0xffffffff，如果自动复位次数超过33次，则会宕机。
'''


