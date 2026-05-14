#include <algorithm>

double DoublyRobustUpdate(double outcome_prediction, double observed_reward, double propensity) {
  double safe_propensity = std::max(propensity, 0.01);
  return outcome_prediction + ((observed_reward - outcome_prediction) / safe_propensity);
}

