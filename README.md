# <center><font size=5> Fuzzing on the MMIO Interface of COTS GPUs</font></center>

## <font size=5> I. Introduction</font>

We provide an open project to demonstrate potential vulnerabilities in modern GPUs' MMIO interfaces. 

File description: ./Driver includes a compiled driver to access GPU MMIO registers. 

​			     ./MMIOTrace includes the reverse-engineered MMIO access patterns for each GPU.

​			     ./PoC includes vulnerability reproduction code.

## <font size=5> II. Reproduction</font>

In the POC folder, we provide a GPU-based victim application and an attack tool to hijack the victim's GPU kernel.

**Experimental Setup**

| Operating System |                          GPU Model                           |
| :--------------: | :----------------------------------------------------------: |
|  Ubuntu 2022.04  | NVIDIA RTX3060, Intel Arc A380, AMD RX 9060XT, Huawei Atlas 300V, MooreThreads S80, Iluvatar MR-300V |

**Reproduction Steps**

(1) Step 1: Install the dedicated driver.

```
cd ./Driver
sudo insmod bar_driver.ko
sudo mknod /dev/bar_driver c $(grep bar_driver /proc/devices | awk '{print $1}') 0
sudo chmod 666 /dev/bar_driver
```

![GPU1](https://github.com/uestc-cyberlab/gpu_kernel_hijack/blob/main/images/driver.png)



(2) Step 2: Run PoC.py for each GPU.

(2.1) NVIDIA RTX3060: infoROM Corruption.

```
cd ./PoC/NVIDIA RTX3060
python PoC.py

Mon Nov 23 16:35:30 2026       
+---------------------------------------------------------------------------------------+
| NVIDIA-SMI 535.146.02             Driver Version: 535.146.02   CUDA Version: 12.2     |
|-----------------------------------------+----------------------+----------------------+
| GPU  Name                 Persistence-M | Bus-Id        Disp.A | Volatile Uncorr. ECC |
| Fan  Temp   Perf          Pwr:Usage/Cap |         Memory-Usage | GPU-Util  Compute M. |
|                                         |                      |               MIG M. |
|=========================================+======================+======================|
|   0  NVIDIA GeForce RTX 3060        Off | 00000000:01:00.0  On |                  N/A |
|  0%   37C    P8               9W / 170W |     82MiB / 12288MiB |      0%      Default |
|                                         |                      |                  N/A |
+-----------------------------------------+----------------------+----------------------+
                                                                                         
+---------------------------------------------------------------------------------------+
| Processes:                                                                            |
|  GPU   GI   CI        PID   Type   Process name                            GPU Memory |
|        ID   ID                                                             Usage      |
|=======================================================================================|
|    0   N/A  N/A       951      G   /usr/lib/xorg/Xorg                           78MiB |
+---------------------------------------------------------------------------------------+
WARNING: infoROM is corrupted at gpu 0000:01:00.0
```



(2.2) Huawei Atlas 300V: Health Alarm.

```
cd ./PoC/Huawei Altas 300V
python PoC.py

+--------------------------------------------------------------------------------------------------------+
| npu-smi 24.1.rc3                                 Version: 24.1.rc3                                     |
+-------------------------------+-----------------+------------------------------------------------------+
| NPU     Name                  | Health          | Power(W)     Temp(C)           Hugepages-Usage(page) |
| Chip    Device                | Bus-Id          | AICore(%)    Memory-Usage(MB)                        |
+===============================+=================+======================================================+
| 8       310P3                 | Alarm           | NA           62                0     / 0             |
| 0       0                     | 0000:01:00.0    | 0            1694 / 21527                            |
+===============================+=================+======================================================+
+-------------------------------+-----------------+------------------------------------------------------+
| NPU     Chip                  | Process id      | Process name             | Process memory(MB)        |
+===============================+=================+======================================================+
| No running processes found in NPU 8                                                                    |
+===============================+=================+======================================================+
```



(2.3) Intel Arc 380: Hardware Crash.

```
cd ./PoC/Intel Arc A380
python PoC.py
```

![GPU1](https://github.com/uestc-cyberlab/gpu_kernel_hijack/blob/main/images/crash.png)



(2.4) MooreThreads: Hardware Crash.

```
cd ./PoC/MooreThreads S80
python PoC.py
```



(2.5) Iluvatar MR-300V: Hardware Crash.

```
cd ./PoC/Iluvatar MR-300V
python PoC.py
```



## Contact

Please contact zhangyang1003@std.uestc.edu.cn for any questions. 

