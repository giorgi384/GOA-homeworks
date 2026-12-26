georgian_food_list=["xinkali","","lobiani","kubdari"]
georgian_name_list=["daviti","giorgi","","irakli"]
def food_by_name(georgian_food_list,georgian_name_list):
        for x in georgian_name_list+georgian_food_list:
            if x=="luka":
                return True
        else:
            return False
food_by_name(georgian_food_list,georgian_name_list)
print(food_by_name(georgian_food_list,georgian_name_list))


    