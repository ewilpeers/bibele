def sējums_šis(lapa):
    if not lapa: return
    l = int(lapa)
    if l>=1 and l<=6: return 0, "(Sahkuma wahks)"
    if l>=7 and l<=1357: return 1, "(Herzen CAROLO XI)"
    if l>=1361 and l<= 1862: return 2, "(Tie Prawieshi wissi Latwiski)"
    if l>=1863 and l<= 2176: return 3, "(Apocrypha lihdzi ne turramas tomer derrigas)"
    if l>=2177 and l<=2692: return 4, "(Jauns Testaments Deewa Swehtais Wards [P.t.K.J.K])"
    if l>=2693 and l<=2694: return 5, "(Beigu wahks)"
    raise Exception("out of book range")

def lapa_šī(lapa):
    if not lapa: return
    l = int(lapa)
    if l>=1 and l<=6: return lapa
    if l>=7 and l<=1357: 
        #if l==
        if l>28 and l<66:
            return lapa-14
        else:
            if l<80:
                return lapa - 12
            elif l < 830:
                return lapa - 64
            elif l< 864: 
                return lapa - 62
            else:
                return lapa - 130
    if l>=1361 and l<= 1862: 
        if l>1531 and l<=1543:
            return lapa-1356
        elif l>=1544:
            return lapa-1410
        else:
            return lapa-1358
    if l>=1863 and l<= 2176:
        if l <2096:
            return lapa-1864
        else:
            return lapa-1874
    if l>=2177 and l<=2692: 
        if l<2686:
            return lapa-2180
        else:
            return lapa-2182
    if l>=2693 and l<=2694: return lapa-2692
    raise Exception("out of book range")
if __name__ == 'main':
    def assert_lš(n, r):
        assert lapa_šī(n) == r, f"\npag: {n}\n\nexp: {r}\ngot: {lapa_šī(n)}"
        print(f"{n} ok")
    #pagenum sm set, page@ gluck Bible
    assert_lš(14, 2)
    assert_lš(53, 39)
    assert_lš(65, 51)
    ## 52, 53 missing???? - not missing, moved !
    assert_lš(66, 54)
    assert_lš(74, 62)  
    assert_lš(79, 67)
    #resets (here 52 53 included <--no, @864 moved++
    assert_lš(80, 16)
    assert_lš(99, 35)
    assert_lš(139, 75)
    assert_lš(289, 225)
    assert_lš(543, 479)
    assert_lš(677, 613)
    assert_lš(763, 699)
    assert_lš(829, 765)
    # 6, 7 missing?????
    assert_lš(830, 768)
    assert_lš(860, 798)
    # resets, drop back to 734
    assert_lš(864, 734)
    
    assert_lš(920, 790)
    assert_lš(972, 842)
    
    
    assert_lš(1357, 1227)
    # ~~~~~~~~~~~~~~~~~~~ set 2
    print("~"*25, "set 2", "~"*25)
    assert_lš(1381, 23)
    assert_lš(1515, 157)
    assert_lš(1531, 173)
    # skips 174, 175
    assert_lš(1532, 176)
    assert_lš(1536, 180)
    assert_lš(1543, 187)
    # rescans()
    assert_lš(1544, 134)
    assert_lš(1661, 251)
    assert_lš(1738, 328)
    assert_lš(1861, 451)
    print("~"*25, "set 3", "~"*25)
    assert_lš(1866, 2)
    assert_lš(1934, 70)
    assert_lš(2005, 141)
    assert_lš(2094, 230)
    assert_lš(2095, 231)
    # rescans()
    assert_lš(2096, 222)
    assert_lš(2115, 241)
    assert_lš(2130, 256)
    assert_lš(2145, 271)
    assert_lš(2175, 301)
    print("~"*25, "set 4", "~"*25)
    assert_lš(2182, 2)
    assert_lš(2441, 261)
    ### rescans() <---- treat as 262 page(!)
    #assert_lš(2442, 260)
    assert_lš(2443, 263)
    assert_lš(2540, 360)
    assert_lš(2571, 391)
    assert_lš(2620, 440)
    assert_lš(2670, 490)
    assert_lš(2685, 505)
    # rescans() with fingers :O
    assert_lš(2686, 504)
    assert_lš(2690, 508)