def simulate(forecast,risk):
 return [{"strategy":"EXPEDITE","cost":15000+risk*50,"service":97},{"strategy":"REALLOCATE","cost":10000+risk*20,"service":92},{"strategy":"HYBRID","cost":12000+risk*30,"service":96}]
