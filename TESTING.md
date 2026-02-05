# Sample Agriculture Questions for Testing

## Easy Questions (General Knowledge)

1. **What is the best fertilizer for rice cultivation?**
   - Expected: NPK ratios, urea recommendations, organic options

2. **How to prevent pest attacks in tomato plants?**
   - Expected: Neem oil, crop rotation, companion planting

3. **What are the symptoms of leaf blight disease?**
   - Expected: Brown spots, wilting, prevention methods

4. **When is the best time to plant wheat in North India?**
   - Expected: October-November, Rabi season

5. **How much water does cotton need?**
   - Expected: Irrigation schedule, water requirements

## Intermediate Questions

6. **What is the difference between organic and chemical fertilizers?**

7. **How to improve soil fertility naturally?**

8. **What are the signs of nitrogen deficiency in crops?**

9. **How to control aphids without pesticides?**

10. **What is crop rotation and why is it important?**

## Advanced Questions

11. **How to manage soil pH for different crops?**

12. **What are the best practices for drip irrigation?**

13. **How to identify and treat fungal infections in crops?**

14. **What is integrated pest management (IPM)?**

15. **How to prepare compost for organic farming?**

## Language-Specific Testing

Test the same question in different languages:

- **English**: "What is the best fertilizer for rice?"
- **Hindi**: "चावल के लिए सबसे अच्छा उर्वरक क्या है?"
- **Tamil**: "நெல் பயிருக்கு சிறந்த உரம் எது?"
- **Malayalam**: "നെല്ലിന് ഏറ്റവും നല്ല വളം എന്താണ്?"

## Edge Cases

16. **Empty query**: "" (should show error)

17. **Very long query**: "I have a 5-acre farm in Punjab and I want to know everything about rice cultivation including the best varieties, fertilizer schedule, irrigation methods, pest control, disease management, harvesting time, and storage techniques. What should I do?"

18. **Non-agriculture question**: "What is the capital of France?" (AI should still answer but may not have context)

19. **Gibberish**: "asdfghjkl" (AI should ask for clarification)

## Expected Behavior

- ✅ Responses should be practical and actionable
- ✅ Should mention specific quantities/timings when possible
- ✅ Should prioritize sustainable/cost-effective solutions
- ✅ Should admit when unsure rather than guessing
- ✅ Loading indicator should appear while processing
- ✅ Errors should be handled gracefully

## Testing Checklist

- [ ] All 4 languages can be selected
- [ ] Messages appear in chat bubbles
- [ ] User messages on right, bot on left
- [ ] Timestamps are displayed
- [ ] Loading spinner shows during API call
- [ ] Error messages display if backend is down
- [ ] Chat auto-scrolls to latest message
- [ ] Input field clears after sending
- [ ] Send button is disabled when input is empty
- [ ] Mobile responsive design works
