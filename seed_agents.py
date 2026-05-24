import requests
import time

API_URL = "http://localhost:8000/api/v1/agents/"

agents = [
    {"agent_name": "x-agent", "display_name": "X-Agent", "category": "trading", "description": "AI交易信号与跟单，人类意图转化为功能性Agent。Build X-Agent Hackathon主办项目。", "website_url": "https://x-agent.io", "twitter_url": "https://twitter.com/xagent", "is_featured": True, "owner_id": 1},
    {"agent_name": "coinbase-agentkit", "display_name": "Coinbase Agent Kit", "category": "trading", "description": "链上Alpha分析与风控执行，Coinbase官方工具包。开源免费。", "website_url": "https://github.com/coinbase/agentkit", "github_url": "https://github.com/coinbase/agentkit", "is_featured": True, "owner_id": 1},
    {"agent_name": "polymarket", "display_name": "Polymarket Agent", "category": "prediction", "description": "事件结果预测与市场情绪分析，去中心化预测市场。免费参与。", "website_url": "https://polymarket.com", "twitter_url": "https://twitter.com/polymarket", "is_featured": True, "owner_id": 1},
    {"agent_name": "sleepless-ai", "display_name": "Sleepless AI", "category": "gaming", "description": "Web3游戏与资产交互，AI伴侣养成。免费试玩。", "website_url": "https://sleeplessai.net", "twitter_url": "https://twitter.com/sleeplessai", "owner_id": 1},
    {"agent_name": "fetch-ai", "display_name": "Fetch.ai Agent", "category": "analysis", "description": "AI驱动的数据分析与自动化任务执行。免费注册测试网。", "website_url": "https://fetch.ai", "github_url": "https://github.com/fetchai", "owner_id": 1},
    {"agent_name": "olas", "display_name": "Autonolas (Olas)", "category": "planning", "description": "AI驱动的财富/人生规划，去中心化AI服务。免费运行Agent。", "website_url": "https://olas.network", "github_url": "https://github.com/valory-xyz", "owner_id": 1},
    {"agent_name": "chainlink-functions", "display_name": "Chainlink Functions", "category": "analysis", "description": "链上数据挖掘与自定义计算，每月免费额度。", "website_url": "https://chain.link/functions", "docs_url": "https://docs.chain.link/chainlink-functions", "owner_id": 1},
    {"agent_name": "the-graph", "display_name": "The Graph Agent", "category": "analysis", "description": "链上数据索引与查询，Web3的Google。免费查询额度。", "website_url": "https://thegraph.com", "docs_url": "https://thegraph.com/docs", "owner_id": 1},
    {"agent_name": "galadriel", "display_name": "Galadriel Agent", "category": "analysis", "description": "链上AI推理与智能合约交互，免费测试网。", "website_url": "https://galadriel.com", "twitter_url": "https://twitter.com/galadriel", "owner_id": 1},
    {"agent_name": "biconomy", "display_name": "Biconomy AA", "category": "trading", "description": "智能账户与Gas抽象，降低Web3操作门槛。免费SDK。", "website_url": "https://biconomy.io", "docs_url": "https://docs.biconomy.io", "owner_id": 1},
]

success = 0
fail = 0
for agent in agents:
    try:
        res = requests.post(API_URL, json=agent, timeout=5)
        if res.status_code == 200:
            print(f"  [OK] {agent['agent_name']}")
            success += 1
        else:
            print(f"  [FAIL] {agent['agent_name']}: {res.status_code} {res.text[:100]}")
            fail += 1
    except Exception as e:
        print(f"  [ERROR] {agent['agent_name']}: {e}")
        fail += 1
    time.sleep(0.2)

print(f"\nResult: {success} seeded, {fail} failed")

# Verify
res = requests.get(API_URL, timeout=5)
agents_data = res.json()
print(f"Total agents in DB: {len(agents_data)}")
if agents_data:
    for a in agents_data[:3]:
        print(f"  - {a['agent_name']}: {a['display_name']} [{a['category']}]")
