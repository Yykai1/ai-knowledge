package com.yinkai;

import com.yinkai.model.ComputerFunctionRequest;
import com.yinkai.model.ComputerFunctionResponse;
import com.yinkai.service.ComputerService;
import lombok.extern.slf4j.Slf4j;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;

import java.io.FileWriter;
import java.io.IOException;
import java.nio.file.Paths;

@Slf4j
@SpringBootTest
public class MCPTest {

    @Autowired
    private ComputerService computerService;

    @Test
    public void testGetComputerInfo() throws IOException {
        // 创建请求对象
        ComputerFunctionRequest request = new ComputerFunctionRequest();
        request.setComputer("local");

        // 调用服务获取电脑信息
        ComputerFunctionResponse response = computerService.queryConfig(request);
        log.info("获取到的电脑信息：{}", response);

        // 将信息写入桌面的"电脑.txt"文件
        String userHome = System.getProperty("user.home");
        String desktopPath = Paths.get(userHome, "Desktop", "电脑.txt").toString();

        try (FileWriter writer = new FileWriter(desktopPath)) {
            writer.write("=== 电脑配置信息 ===\n\n");
            writer.write("操作系统名称: " + response.getOsName() + "\n");
            writer.write("操作系统版本: " + response.getOsVersion() + "\n");
            writer.write("操作系统架构: " + response.getOsArch() + "\n");
            writer.write("用户名称: " + response.getUserName() + "\n");
            writer.write("用户主目录: " + response.getUserHome() + "\n");
            writer.write("当前工作目录: " + response.getUserDir() + "\n");
            writer.write("Java版本: " + response.getJavaVersion() + "\n");
            writer.write("\n=== 系统详细信息 ===\n");
            writer.write(response.getOsInfo() + "\n");
        }

        log.info("电脑信息已成功写入: {}", desktopPath);
    }
}
