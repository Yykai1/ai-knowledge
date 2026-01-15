package com.yinkai.model;

import lombok.Data;

@Data
public class ComputerFunctionResponse {
    private String osName;
    private String osVersion;
    private String osArch;
    private String userName;
    private String userHome;
    private String userDir;
    private String javaVersion;
    private String osInfo;
}
