from datetime import datetime, timedelta

COUNTRIES = {
    "japan": {
        "name": "日本",
        "flag": "🇯🇵",
        "continent": "亚洲",
        "visa_types": {
            "tourist": {
                "name": "旅游签证",
                "description": "单次/多次旅游签证",
                "processing_days": 5,
                "validity_days": 90,
                "stay_days": 15,
                "required_documents": [
                    {"id": "doc1", "name": "护照原件", "status": "pending", "category": "基础材料", "notes": "有效期6个月以上，空白页2页以上"},
                    {"id": "doc2", "name": "照片2张", "status": "pending", "category": "基础材料", "notes": "4.5cm×4.5cm，白底，近3个月内"},
                    {"id": "doc3", "name": "申请表", "status": "pending", "category": "申请材料", "notes": "填写完整并签名"},
                    {"id": "doc4", "name": "在职证明", "status": "pending", "category": "财务证明", "notes": "公司抬头，职位，收入，准假证明"},
                    {"id": "doc5", "name": "银行流水", "status": "pending", "category": "财务证明", "notes": "近6个月，余额5万以上"},
                    {"id": "doc6", "name": "行程单", "status": "pending", "category": "行程材料", "notes": "详细的每日行程安排"},
                    {"id": "doc7", "name": "机票酒店预订单", "status": "pending", "category": "行程材料", "notes": "无需付款，预订单即可"},
                ],
                "timeline": [
                    {"id": "tl1", "title": "准备材料", "date_offset": -15, "status": "upcoming", "description": "收集并准备所有申请材料"},
                    {"id": "tl2", "title": "预约递交", "date_offset": -10, "status": "upcoming", "description": "在线预约签证中心递交时间"},
                    {"id": "tl3", "title": "递交材料", "date_offset": -7, "status": "upcoming", "description": "到签证中心递交材料和录指纹"},
                    {"id": "tl4", "title": "使馆审核", "date_offset": -5, "status": "upcoming", "description": "使馆进行背景调查和审核"},
                    {"id": "tl5", "title": "等待出签", "date_offset": -2, "status": "upcoming", "description": "等待签证结果，通常3-5个工作日"},
                    {"id": "tl6", "title": "领取护照", "date_offset": 0, "status": "upcoming", "description": "领取护照，确认签证信息"},
                ],
                "costs": [
                    {"id": "cost1", "name": "签证费", "amount": 200, "currency": "CNY", "category": "官方费用", "description": "使馆收取的签证申请费"},
                    {"id": "cost2", "name": "服务费", "amount": 180, "currency": "CNY", "category": "服务费用", "description": "签证中心服务费"},
                    {"id": "cost3", "name": "照片", "amount": 50, "currency": "CNY", "category": "材料费用", "description": "签证照片拍摄"},
                    {"id": "cost4", "name": "快递费", "amount": 60, "currency": "CNY", "category": "服务费用", "description": "护照寄回费用（可选）"},
                    {"id": "cost5", "name": "保险费", "amount": 80, "currency": "CNY", "category": "推荐费用", "description": "旅行保险（建议购买）"},
                ],
                "risks": [
                    {"id": "risk1", "level": "high", "title": "材料不齐", "description": "如果材料不完整可能会被要求补交，延误审批时间", "mitigation": "提前对照清单准备，找专业机构预审"},
                    {"id": "risk2", "level": "medium", "title": "资金证明不足", "description": "银行流水余额不足或流水不稳定可能导致拒签", "mitigation": "确保余额5万以上，流水稳定，可提供存款证明辅助"},
                    {"id": "risk3", "level": "low", "title": "行程单问题", "description": "行程单过于简单或不合理可能引起怀疑", "mitigation": "准备详细的每日行程，包含酒店、交通安排"},
                    {"id": "risk4", "level": "medium", "title": "电话调查", "description": "使馆可能会打电话给公司核实信息", "mitigation": "提前告知公司前台和HR，确保信息一致"},
                ]
            },
            "business": {
                "name": "商务签证",
                "description": "商务访问、会议、洽谈",
                "processing_days": 7,
                "validity_days": 90,
                "stay_days": 30,
                "required_documents": [
                    {"id": "doc1", "name": "护照原件", "status": "pending", "category": "基础材料", "notes": "有效期6个月以上"},
                    {"id": "doc2", "name": "照片2张", "status": "pending", "category": "基础材料", "notes": "4.5cm×4.5cm，白底"},
                    {"id": "doc3", "name": "申请表", "status": "pending", "category": "申请材料", "notes": "填写完整"},
                    {"id": "doc4", "name": "在职证明", "status": "pending", "category": "公司材料", "notes": "说明商务目的"},
                    {"id": "doc5", "name": "邀请函", "status": "pending", "category": "日方材料", "notes": "日本公司出具的邀请函"},
                    {"id": "doc6", "name": "日方公司资质", "status": "pending", "category": "日方材料", "notes": "法人登记簿誊本"},
                ],
                "timeline": [
                    {"id": "tl1", "title": "准备材料", "date_offset": -20, "status": "upcoming", "description": "收集中日双方材料"},
                    {"id": "tl2", "title": "预约递交", "date_offset": -14, "status": "upcoming", "description": "预约签证中心"},
                    {"id": "tl3", "title": "递交材料", "date_offset": -10, "status": "upcoming", "description": "递交申请"},
                    {"id": "tl4", "title": "审核中", "date_offset": -7, "status": "upcoming", "description": "使馆审核商务背景"},
                    {"id": "tl5", "title": "出签", "date_offset": 0, "status": "upcoming", "description": "领取签证"},
                ],
                "costs": [
                    {"id": "cost1", "name": "签证费", "amount": 400, "currency": "CNY", "category": "官方费用", "description": "商务签证费"},
                    {"id": "cost2", "name": "服务费", "amount": 180, "currency": "CNY", "category": "服务费用", "description": "签证中心服务费"},
                ],
                "risks": [
                    {"id": "risk1", "level": "high", "title": "邀请函问题", "description": "邀请函信息不全或不正规可能拒签", "mitigation": "确保日方邀请函包含所有必要信息"},
                ]
            }
        }
    },
    "usa": {
        "name": "美国",
        "flag": "🇺🇸",
        "continent": "北美洲",
        "visa_types": {
            "b1b2": {
                "name": "B1/B2旅游商务签",
                "description": "旅游、探亲、商务",
                "processing_days": 14,
                "validity_days": 3650,
                "stay_days": 180,
                "required_documents": [
                    {"id": "doc1", "name": "护照原件", "status": "pending", "category": "基础材料", "notes": "有效期6个月以上"},
                    {"id": "doc2", "name": "DS-160确认页", "status": "pending", "category": "申请材料", "notes": "在线填写并打印"},
                    {"id": "doc3", "name": "预约确认信", "status": "pending", "category": "申请材料", "notes": "面签预约确认"},
                    {"id": "doc4", "name": "照片", "status": "pending", "category": "基础材料", "notes": "51mm×51mm白底，近6个月"},
                    {"id": "doc5", "name": "在职证明", "status": "pending", "category": "约束力材料", "notes": "公司准假证明"},
                    {"id": "doc6", "name": "银行流水", "status": "pending", "category": "财务材料", "notes": "近6个月流水"},
                    {"id": "doc7", "name": "房产证明", "status": "pending", "category": "约束力材料", "notes": "房产证复印件"},
                    {"id": "doc8", "name": "行程单", "status": "pending", "category": "行程材料", "notes": "简要行程安排"},
                ],
                "timeline": [
                    {"id": "tl1", "title": "填写DS-160", "date_offset": -30, "status": "upcoming", "description": "在线填写申请表"},
                    {"id": "tl2", "title": "预约面签", "date_offset": -25, "status": "upcoming", "description": "支付签证费并预约面签时间"},
                    {"id": "tl3", "title": "准备材料", "date_offset": -20, "status": "upcoming", "description": "准备所有支持性材料"},
                    {"id": "tl4", "title": "面签", "date_offset": -14, "status": "upcoming", "description": "到使馆面谈，通常5分钟"},
                    {"id": "tl5", "title": "行政审核", "date_offset": -7, "status": "upcoming", "description": "如被check，等待行政审核"},
                    {"id": "tl6", "title": "取签", "date_offset": 0, "status": "upcoming", "description": "护照寄回或自取"},
                ],
                "costs": [
                    {"id": "cost1", "name": "签证费", "amount": 1170, "currency": "CNY", "category": "官方费用", "description": "MRV签证申请费"},
                    {"id": "cost2", "name": "EVUS登记", "amount": 0, "currency": "CNY", "category": "官方费用", "description": "电子签证更新系统（免费）"},
                    {"id": "cost3", "name": "照片", "amount": 50, "currency": "CNY", "category": "材料费用", "description": "签证照片"},
                    {"id": "cost4", "name": "面签交通", "amount": 500, "currency": "CNY", "category": "其他费用", "description": "到使馆面签的交通住宿"},
                ],
                "risks": [
                    {"id": "risk1", "level": "high", "title": "面签表现", "description": "面签回答不当可能直接拒签", "mitigation": "提前熟悉自己的申请材料，回答简洁自信"},
                    {"id": "risk2", "level": "high", "title": "移民倾向", "description": "签证官可能怀疑有移民倾向", "mitigation": "提供充分的国内约束力证明（房产、工作、家庭）"},
                    {"id": "risk3", "level": "medium", "title": "行政审核", "description": "敏感专业或背景可能被行政审核", "mitigation": "准备详细的简历和行程，如实回答"},
                    {"id": "risk4", "level": "low", "title": "材料造假", "description": "发现材料造假将永久拒签", "mitigation": "所有材料必须真实，不要造假"},
                ]
            }
        }
    },
    "uk": {
        "name": "英国",
        "flag": "🇬🇧",
        "continent": "欧洲",
        "visa_types": {
            "standard": {
                "name": "标准访问签证",
                "description": "旅游、探亲、商务",
                "processing_days": 15,
                "validity_days": 730,
                "stay_days": 180,
                "required_documents": [
                    {"id": "doc1", "name": "护照原件", "status": "pending", "category": "基础材料", "notes": "有效期6个月以上"},
                    {"id": "doc2", "name": "申请表", "status": "pending", "category": "申请材料", "notes": "在线填写"},
                    {"id": "doc3", "name": "照片", "status": "pending", "category": "基础材料", "notes": "45mm×35mm白底"},
                    {"id": "doc4", "name": "在职证明", "status": "pending", "category": "工作材料", "notes": "公司抬头纸"},
                    {"id": "doc5", "name": "银行流水", "status": "pending", "category": "财务材料", "notes": "近3个月流水"},
                    {"id": "doc6", "name": "存款证明", "status": "pending", "category": "财务材料", "notes": "建议5万以上，冻结3个月"},
                    {"id": "doc7", "name": "行程单", "status": "pending", "category": "行程材料", "notes": "详细行程"},
                    {"id": "doc8", "name": "酒店预订单", "status": "pending", "category": "行程材料", "notes": "全程酒店"},
                ],
                "timeline": [
                    {"id": "tl1", "title": "在线申请", "date_offset": -25, "status": "upcoming", "description": "填写申请表并缴费"},
                    {"id": "tl2", "title": "预约递交", "date_offset": -20, "status": "upcoming", "description": "预约签证中心"},
                    {"id": "tl3", "title": "递交材料", "date_offset": -15, "status": "upcoming", "description": "到签证中心录指纹照相"},
                    {"id": "tl4", "title": "审核中", "date_offset": -10, "status": "upcoming", "description": "UKVI审核申请"},
                    {"id": "tl5", "title": "出签", "date_offset": 0, "status": "upcoming", "description": "收到护照"},
                ],
                "costs": [
                    {"id": "cost1", "name": "签证费", "amount": 860, "currency": "CNY", "category": "官方费用", "description": "标准访问签证费"},
                    {"id": "cost2", "name": "服务费", "amount": 220, "currency": "CNY", "category": "服务费用", "description": "签证中心服务费"},
                    {"id": "cost3", "name": "短信通知", "amount": 30, "currency": "CNY", "category": "可选服务", "description": "进度短信通知"},
                    {"id": "cost4", "name": "快递费", "amount": 60, "currency": "CNY", "category": "可选服务", "description": "护照寄回"},
                ],
                "risks": [
                    {"id": "risk1", "level": "high", "title": "资金来源不明", "description": "大额突然存入可能引起怀疑", "mitigation": "提供稳定的工资流水，提前准备存款"},
                    {"id": "risk2", "level": "medium", "title": "翻译问题", "description": "中文材料需要专业翻译", "mitigation": "所有非英文材料需提供翻译件"},
                ]
            }
        }
    },
    "australia": {
        "name": "澳大利亚",
        "flag": "🇦🇺",
        "continent": "大洋洲",
        "visa_types": {
            "tourist": {
                "name": "旅游签证（600类）",
                "description": "旅游、探亲",
                "processing_days": 20,
                "validity_days": 365,
                "stay_days": 90,
                "required_documents": [
                    {"id": "doc1", "name": "护照扫描件", "status": "pending", "category": "基础材料", "notes": "彩色扫描件"},
                    {"id": "doc2", "name": "照片", "status": "pending", "category": "基础材料", "notes": "近6个月照片"},
                    {"id": "doc3", "name": "在职证明", "status": "pending", "category": "工作材料", "notes": "英文或附翻译"},
                    {"id": "doc4", "name": "银行流水", "status": "pending", "category": "财务材料", "notes": "近3个月"},
                    {"id": "doc5", "name": "行程计划", "status": "pending", "category": "行程材料", "notes": "简要行程"},
                ],
                "timeline": [
                    {"id": "tl1", "title": "在线注册", "date_offset": -30, "status": "upcoming", "description": "注册ImmiAccount"},
                    {"id": "tl2", "title": "准备材料", "date_offset": -25, "status": "upcoming", "description": "扫描所有材料"},
                    {"id": "tl3", "title": "在线递交", "date_offset": -20, "status": "upcoming", "description": "上传材料并缴费"},
                    {"id": "tl4", "title": "审核中", "date_offset": -10, "status": "upcoming", "description": "移民局审核"},
                    {"id": "tl5", "title": "下签", "date_offset": 0, "status": "upcoming", "description": "收到电子签证"},
                ],
                "costs": [
                    {"id": "cost1", "name": "签证费", "amount": 1500, "currency": "CNY", "category": "官方费用", "description": "600类签证申请费"},
                    {"id": "cost2", "name": "服务费", "amount": 0, "currency": "CNY", "category": "服务费用", "description": "在线申请无服务费"},
                ],
                "risks": [
                    {"id": "risk1", "level": "medium", "title": "电话调查", "description": "可能电话核实工作信息", "mitigation": "确保公司信息准确"},
                ]
            }
        }
    },
    "germany": {
        "name": "德国",
        "flag": "🇩🇪",
        "continent": "欧洲",
        "visa_types": {
            "schengen": {
                "name": "申根签证",
                "description": "德国及申根区旅游",
                "processing_days": 10,
                "validity_days": 90,
                "stay_days": 90,
                "required_documents": [
                    {"id": "doc1", "name": "护照原件", "status": "pending", "category": "基础材料", "notes": "有效期6个月以上"},
                    {"id": "doc2", "name": "申请表", "status": "pending", "category": "申请材料", "notes": "在线填写打印"},
                    {"id": "doc3", "name": "照片", "status": "pending", "category": "基础材料", "notes": "35mm×45mm白底"},
                    {"id": "doc4", "name": "旅行保险", "status": "pending", "category": "强制材料", "notes": "保额3万欧元以上"},
                    {"id": "doc5", "name": "机票预订单", "status": "pending", "category": "行程材料", "notes": "往返机票"},
                    {"id": "doc6", "name": "酒店预订单", "status": "pending", "category": "行程材料", "notes": "全程酒店"},
                    {"id": "doc7", "name": "在职证明", "status": "pending", "category": "工作材料", "notes": "准假证明"},
                    {"id": "doc8", "name": "银行流水", "status": "pending", "category": "财务材料", "notes": "近3个月"},
                ],
                "timeline": [
                    {"id": "tl1", "title": "准备材料", "date_offset": -20, "status": "upcoming", "description": "按清单准备"},
                    {"id": "tl2", "title": "预约递交", "date_offset": -15, "status": "upcoming", "description": "在线预约"},
                    {"id": "tl3", "title": "递交材料", "date_offset": -10, "status": "upcoming", "description": "录指纹"},
                    {"id": "tl4", "title": "审核", "date_offset": -5, "status": "upcoming", "description": "使馆审核"},
                    {"id": "tl5", "title": "出签", "date_offset": 0, "status": "upcoming", "description": "领取签证"},
                ],
                "costs": [
                    {"id": "cost1", "name": "签证费", "amount": 480, "currency": "CNY", "category": "官方费用", "description": "申根签证费"},
                    {"id": "cost2", "name": "服务费", "amount": 180, "currency": "CNY", "category": "服务费用", "description": "签证中心服务费"},
                    {"id": "cost3", "name": "保险费", "amount": 150, "currency": "CNY", "category": "强制费用", "description": "旅行保险"},
                ],
                "risks": [
                    {"id": "risk1", "level": "high", "title": "行程不符", "description": "首入国不是德国但申请德国签有风险", "mitigation": "确保德国是停留时间最长的国家"},
                    {"id": "risk2", "level": "medium", "title": "保险问题", "description": "保险不符合要求直接拒签", "mitigation": "购买符合申根要求的保险"},
                ]
            }
        }
    },
    "korea": {
        "name": "韩国",
        "flag": "🇰🇷",
        "continent": "亚洲",
        "visa_types": {
            "tourist": {
                "name": "旅游签证",
                "description": "单次/多次旅游",
                "processing_days": 4,
                "validity_days": 90,
                "stay_days": 30,
                "required_documents": [
                    {"id": "doc1", "name": "护照原件", "status": "pending", "category": "基础材料", "notes": "有效期6个月以上"},
                    {"id": "doc2", "name": "照片1张", "status": "pending", "category": "基础材料", "notes": "35mm×45mm白底"},
                    {"id": "doc3", "name": "申请表", "status": "pending", "category": "申请材料", "notes": "填写完整"},
                    {"id": "doc4", "name": "身份证复印件", "status": "pending", "category": "基础材料", "notes": "正反面"},
                    {"id": "doc5", "name": "在职证明", "status": "pending", "category": "工作材料", "notes": "公司开具"},
                    {"id": "doc6", "name": "社保记录", "status": "pending", "category": "工作材料", "notes": "近6个月"},
                ],
                "timeline": [
                    {"id": "tl1", "title": "准备材料", "date_offset": -10, "status": "upcoming", "description": "简单材料"},
                    {"id": "tl2", "title": "递交申请", "date_offset": -7, "status": "upcoming", "description": "通过旅行社或自送"},
                    {"id": "tl3", "title": "审核", "date_offset": -4, "status": "upcoming", "description": "快速审核"},
                    {"id": "tl4", "title": "出签", "date_offset": 0, "status": "upcoming", "description": "领取签证"},
                ],
                "costs": [
                    {"id": "cost1", "name": "签证费", "amount": 280, "currency": "CNY", "category": "官方费用", "description": "单次签证费"},
                    {"id": "cost2", "name": "服务费", "amount": 120, "currency": "CNY", "category": "服务费用", "description": "旅行社/签证中心服务费"},
                ],
                "risks": [
                    {"id": "risk1", "level": "low", "title": "拒签风险", "description": "韩国签证相对容易，但仍有拒签可能", "mitigation": "材料真实完整"},
                ]
            }
        }
    },
    "france": {
        "name": "法国",
        "flag": "🇫🇷",
        "continent": "欧洲",
        "visa_types": {
            "schengen": {
                "name": "申根签证",
                "description": "法国及申根区旅游",
                "processing_days": 8,
                "validity_days": 90,
                "stay_days": 90,
                "required_documents": [
                    {"id": "doc1", "name": "护照原件", "status": "pending", "category": "基础材料", "notes": "有效期6个月以上"},
                    {"id": "doc2", "name": "申请表", "status": "pending", "category": "申请材料", "notes": "在线填写"},
                    {"id": "doc3", "name": "照片", "status": "pending", "category": "基础材料", "notes": "35mm×45mm"},
                    {"id": "doc4", "name": "旅行保险", "status": "pending", "category": "强制材料", "notes": "3万欧元保额"},
                    {"id": "doc5", "name": "机票酒店", "status": "pending", "category": "行程材料", "notes": "预订单"},
                    {"id": "doc6", "name": "在职证明", "status": "pending", "category": "工作材料", "notes": "准假证明"},
                    {"id": "doc7", "name": "银行流水", "status": "pending", "category": "财务材料", "notes": "近3个月"},
                ],
                "timeline": [
                    {"id": "tl1", "title": "在线预约", "date_offset": -15, "status": "upcoming", "description": "中智法签预约"},
                    {"id": "tl2", "title": "准备材料", "date_offset": -12, "status": "upcoming", "description": "按清单准备"},
                    {"id": "tl3", "title": "递交材料", "date_offset": -8, "status": "upcoming", "description": "录指纹"},
                    {"id": "tl4", "title": "审核", "date_offset": -3, "status": "upcoming", "description": "法国使馆审核"},
                    {"id": "tl5", "title": "出签", "date_offset": 0, "status": "upcoming", "description": "取回护照"},
                ],
                "costs": [
                    {"id": "cost1", "name": "签证费", "amount": 480, "currency": "CNY", "category": "官方费用", "description": "申根签证费"},
                    {"id": "cost2", "name": "服务费", "amount": 239, "currency": "CNY", "category": "服务费用", "description": "中智法签服务费"},
                ],
                "risks": [
                    {"id": "risk1", "level": "medium", "title": "预约紧张", "description": "旺季预约可能需要提前很久", "mitigation": "提前1-2个月规划"},
                ]
            }
        }
    },
    "singapore": {
        "name": "新加坡",
        "flag": "🇸🇬",
        "continent": "亚洲",
        "visa_types": {
            "tourist": {
                "name": "旅游签证",
                "description": "旅游访问",
                "processing_days": 3,
                "validity_days": 63,
                "stay_days": 30,
                "required_documents": [
                    {"id": "doc1", "name": "护照扫描件", "status": "pending", "category": "基础材料", "notes": "有效期6个月以上"},
                    {"id": "doc2", "name": "照片", "status": "pending", "category": "基础材料", "notes": "35mm×45mm白底"},
                    {"id": "doc3", "name": "身份证", "status": "pending", "category": "基础材料", "notes": "正反面扫描件"},
                    {"id": "doc4", "name": "在职证明", "status": "pending", "category": "工作材料", "notes": "如有"},
                ],
                "timeline": [
                    {"id": "tl1", "title": "准备材料", "date_offset": -7, "status": "upcoming", "description": "扫描材料"},
                    {"id": "tl2", "title": "提交申请", "date_offset": -5, "status": "upcoming", "description": "通过旅行社提交"},
                    {"id": "tl3", "title": "审核", "date_offset": -3, "status": "upcoming", "description": "1-3个工作日"},
                    {"id": "tl4", "title": "出签", "date_offset": 0, "status": "upcoming", "description": "收到电子签证"},
                ],
                "costs": [
                    {"id": "cost1", "name": "签证费", "amount": 150, "currency": "CNY", "category": "官方费用", "description": "签证费"},
                    {"id": "cost2", "name": "服务费", "amount": 100, "currency": "CNY", "category": "服务费用", "description": "旅行社服务费"},
                ],
                "risks": [
                    {"id": "risk1", "level": "low", "title": "拒签风险", "description": "新加坡签证整体通过率高", "mitigation": "确保材料真实"},
                ]
            }
        }
    },
    "thailand": {
        "name": "泰国",
        "flag": "🇹🇭",
        "continent": "亚洲",
        "visa_types": {
            "tourist": {
                "name": "旅游签证",
                "description": "单次旅游签证",
                "processing_days": 5,
                "validity_days": 90,
                "stay_days": 60,
                "required_documents": [
                    {"id": "doc1", "name": "护照原件", "status": "pending", "category": "基础材料", "notes": "有效期6个月以上，空白页1页以上"},
                    {"id": "doc2", "name": "照片2张", "status": "pending", "category": "基础材料", "notes": "35mm×45mm白底，近6个月内"},
                    {"id": "doc3", "name": "申请表", "status": "pending", "category": "申请材料", "notes": "填写完整并签名"},
                    {"id": "doc4", "name": "在职证明", "status": "pending", "category": "工作材料", "notes": "公司抬头，职位，收入"},
                    {"id": "doc5", "name": "存款证明", "status": "pending", "category": "财务材料", "notes": "1万元以上，冻结3个月"},
                    {"id": "doc6", "name": "机票酒店预订单", "status": "pending", "category": "行程材料", "notes": "往返机票+全程酒店"},
                ],
                "timeline": [
                    {"id": "tl1", "title": "准备材料", "date_offset": -14, "status": "upcoming", "description": "准备所有申请材料"},
                    {"id": "tl2", "title": "预约递交", "date_offset": -10, "status": "upcoming", "description": "在线预约或直接递交"},
                    {"id": "tl3", "title": "递交材料", "date_offset": -7, "status": "upcoming", "description": "到签证中心递交"},
                    {"id": "tl4", "title": "使馆审核", "date_offset": -5, "status": "upcoming", "description": "使馆审核申请"},
                    {"id": "tl5", "title": "出签", "date_offset": 0, "status": "upcoming", "description": "领取签证"},
                ],
                "costs": [
                    {"id": "cost1", "name": "签证费", "amount": 230, "currency": "CNY", "category": "官方费用", "description": "单次旅游签证费"},
                    {"id": "cost2", "name": "服务费", "amount": 120, "currency": "CNY", "category": "服务费用", "description": "签证中心服务费"},
                    {"id": "cost3", "name": "保险费", "amount": 50, "currency": "CNY", "category": "推荐费用", "description": "旅行保险"},
                ],
                "risks": [
                    {"id": "risk1", "level": "low", "title": "拒签风险", "description": "泰国签证整体通过率较高", "mitigation": "材料真实完整即可"},
                    {"id": "risk2", "level": "medium", "title": "落地签排队", "description": "落地签高峰期可能排队很久", "mitigation": "建议提前办理贴纸签或电子签"},
                ]
            },
            "evisa": {
                "name": "电子签证",
                "description": "泰国电子签证",
                "processing_days": 3,
                "validity_days": 90,
                "stay_days": 30,
                "required_documents": [
                    {"id": "doc1", "name": "护照扫描件", "status": "pending", "category": "基础材料", "notes": "有效期6个月以上"},
                    {"id": "doc2", "name": "电子照片", "status": "pending", "category": "基础材料", "notes": "4x6cm白底电子照"},
                    {"id": "doc3", "name": "机票预订单", "status": "pending", "category": "行程材料", "notes": "往返机票"},
                    {"id": "doc4", "name": "酒店预订单", "status": "pending", "category": "行程材料", "notes": "全程酒店"},
                ],
                "timeline": [
                    {"id": "tl1", "title": "在线申请", "date_offset": -7, "status": "upcoming", "description": "泰国电子签官网申请"},
                    {"id": "tl2", "title": "等待审核", "date_offset": -5, "status": "upcoming", "description": "使馆审核"},
                    {"id": "tl3", "title": "出签", "date_offset": 0, "status": "upcoming", "description": "收到电子签邮件"},
                ],
                "costs": [
                    {"id": "cost1", "name": "签证费", "amount": 400, "currency": "CNY", "category": "官方费用", "description": "电子签证费"},
                ],
                "risks": [
                    {"id": "risk1", "level": "low", "title": "审核时间", "description": "电子签审核时间可能波动", "mitigation": "提前2周申请"},
                ]
            }
        }
    }
}

CONTINENTS = {
    "亚洲": ["japan", "korea", "singapore", "thailand"],
    "欧洲": ["uk", "germany", "france"],
    "北美洲": ["usa"],
    "大洋洲": ["australia"],
}

def initialize_data():
    pass

def get_country_info(country_code):
    return COUNTRIES.get(country_code)

def get_visa_type_info(country_code, visa_type_code):
    country = get_country_info(country_code)
    if country:
        return country.get("visa_types", {}).get(visa_type_code)
    return None

def get_countries_by_continent(continent):
    return CONTINENTS.get(continent, [])

def get_all_country_codes():
    return list(COUNTRIES.keys())