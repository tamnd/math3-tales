---
title: Đám cháy nhỏ và tất cả các đội cứu hỏa
form: 2
quote: "Lửa đã tắt. Kính mong các đội từ số 4 trở đi thôi đừng đến nữa."
by: "Giấy dán ở cầu thang cung điện"
---

Đám cháy to chừng cái bánh rán. Lửa bén trong một cái sọt giấy, ở căn phòng của cung điện trông ra Phố Dài, đúng chỗ nhà số $0$. Một đứa trẻ thổi phù một cái cũng tắt, nếu có đứa trẻ nào chen vào được đến nơi.

Nhưng các đội cứu hỏa trong vương quốc đã nghe tiếng chuông. Các đội mang số $1,2,3,\dots$, đội nào cũng có một vùng phụ trách trên Phố Dài. Cầu thang chật ních mũ cứu hỏa, mà từ góc phố người ta còn kéo đến mãi không hết. Ai cũng hô rằng đây là vùng của mình, và ai cũng nói đúng.

Cô bé Alice cầm ấm trà của nhà bếp chui qua dưới những cái thang, rồi rót cả ấm vào sọt giấy. Lửa tắt, còn đám đông vẫn cứ đông thêm. Chia một con phố thế nào để nhà nào cũng có người đến giúp, mà trước mỗi cửa chỉ có vài người?

## Ba sắc lệnh

Sáng hôm sau, ba sắc lệnh của nhà vua được dán trong tủ kính cửa hàng ông Nagata, vì chỗ ấy đông người nhòm vào hơn là sách luật.

| Sắc lệnh | Nội dung | Nhà toán học gọi là |
|---|---|---|
| Thứ nhất | Nhà nào cũng nằm trong ít nhất một vùng, và mép vùng không thuộc vùng | **Phủ mở** |
| Thứ hai | Nhà nào cũng có một lân cận, tức một khoảng nhỏ quanh nhà, mà chỉ hữu hạn vùng lấn vào | Các vùng **hữu hạn địa phương** |
| Thứ ba | Ai vẽ vùng mới thì mỗi vùng mới phải nằm gọn trong một vùng cũ | Phủ mới **mịn hơn** phủ cũ |

Một thành phố gọi là **paracompact** nếu lúc nào cũng làm được như thế: nhà vua đưa ra phủ mở nào đi nữa, vẫn có một phủ mở mới giữ được sắc lệnh thứ hai và sắc lệnh thứ ba. Vậy nhà vua ra lệnh thế nào thì cũng không việc gì phải chen chúc.

Phố Dài không có đầu cũng không có cuối, và số nào cũng có nhà, kể cả những số không nguyên. Đội $n$ phụ trách từ nhà $-n$ đến nhà $n$, không kể hai nhà ấy. Vậy vùng của đội là tập mở $(-n;\ n)$. Sắc lệnh thứ nhất được giữ, vì nhà nào cũng nằm trong $(-n;\ n)$ khi $n$ đủ lớn. Nhưng nhà số $0$ nằm trong $(-1;\ 1)$, trong $(-2;\ 2)$, trong $(-3;\ 3)$, và trong tất cả những vùng còn lại. Đám đông là từ đấy mà ra.

![Hình 1. Các vùng cũ trên Phố Dài. Vùng nào cũng chứa nhà số 0. Đầu mút đứt nét không thuộc vùng.](figs/01-vi.svg)

::: {.verse}
**Đủ mặt**

| Đội một mang vòi nước,
| Đội hai mang cái thang.
| Đội ba giẫm chân bạn,
| Đội bốn đứng chắn ngang.
|
| Đội năm và sau nữa
| Đứng kín phố, kín nhà.
| Ai cũng hỏi đám cháy,
| Chẳng ai chỉ được ra.
:::

## Lân cận của ngôi nhà

Sao sắc lệnh thứ hai lại nói đến *lân cận của ngôi nhà* mà không nói luôn đến ngôi nhà? Oliver cho rằng vua chúa vốn thích câu dài. Theo cậu, chỉ cần mỗi nhà nằm trong hữu hạn vùng là được.

Ông Nagata vẽ cho cậu những vùng khác, đúng như thế. Đội trưởng cứu hỏa lo cả con phố. Đội $1$ lo các nhà từ $\frac12$ đến $1$, đội $2$ từ $\frac13$ đến $\frac12$, đội $3$ từ $\frac14$ đến $\frac13$, và cứ thế, vùng nào cũng không kể hai đầu. Không nhà nào bị quên, cũng không nhà nào nằm trong quá hai vùng. Nhà số $0$ thì chỉ nằm trong vùng của đội trưởng. Nhưng lửa đâu có đứng yên ở một con số. Từ nhà số $0$, lửa chỉ cần lan sang phải một chút, ít đến đâu cũng vậy, là chạm ngay vào vô hạn vùng, và cầu thang lại chật ních.

![Hình 2. Các vùng dồn về phía số 0. Không kể vùng là cả con phố, mỗi nhà nằm trong nhiều nhất một vùng, vậy mà lân cận nào của nhà số 0 cũng có vô hạn vùng lấn vào.](figs/02-vi.svg)

"Hữu hạn địa phương" cũng không có nghĩa là chỉ có hữu hạn vùng. Nếu vùng nào cũng có hai đầu thì con phố dài vô tận phải cần vô hạn vùng, vì hữu hạn vùng thế nào cũng dừng ở đâu đó. Từ ấy nghĩa là đứng ở bất kỳ nhà nào mà nhìn thật gần quanh mình, ta không *thấy* vô hạn vùng. Phép cộng cũng được nhờ điều ấy: chỗ nào chỉ có hữu hạn số khác $0$ thì cứ yên tâm mà cộng.

## Gạch bớt không ăn thua

Oliver bèn muốn cho bớt các đội về nhà. Cậu lấy bút chì đỏ gạch tên các vùng, đầu tiên cứ hai vùng gạch một, sau thì mười vùng gạch chín. Nhưng nếu chỉ còn hữu hạn vùng thì vùng rộng nhất cũng phải hết ở đâu đó, và những nhà phía sau cứ thế mà cháy. Còn nếu vẫn còn vô hạn vùng thì nhà số $0$ nằm trong tất cả. Vậy ở đây, chỉ gạch bớt thì không bao giờ giữ được cả sắc lệnh thứ nhất lẫn sắc lệnh thứ hai.

Vì thế sắc lệnh thứ ba cho phép một việc khác: cắt vùng cho nhỏ lại. Với mỗi số nguyên $n$, kể cả số âm, ta cử một đội phụ trách từ $n-1$ đến $n+1$. Giờ thì nhà $2{,}3$ nằm trong vùng quanh $2$ và vùng quanh $3$. Nếu chừa mỗi bên một khoảng $0{,}5$, tức là từ $1{,}8$ đến $2{,}8$, thì có thêm vùng quanh $1$ lấn vào, ngoài ra không còn vùng nào. Lân cận cỡ ấy không bao giờ bị quá ba vùng lấn vào. Và vùng mới nào cũng nằm gọn trong một vùng cũ, chẳng hạn $(1;\ 3)$ nằm trong $(-3;\ 3)$.

![Hình 3. Các vùng mới. Lân cận này của nhà 2,3 có ba vùng lấn vào.](figs/03-vi.svg)

| Các vùng | Bao nhiêu vùng chứa nhà số 0? | Bao nhiêu vùng lấn vào một lân cận nhỏ của số 0? | Sắc lệnh thứ hai |
|---|---|---|---|
| $(-n;\ n)$ với $n=1,2,3,\dots$ | tất cả | tất cả | không giữ được |
| cả con phố, và $(\frac1{n+1};\ \frac1n)$ với $n=1,2,3,\dots$ | một | vô hạn vùng | không giữ được |
| $(n-1;\ n+1)$ với mỗi số nguyên $n$ | một | ba | giữ được |

Đấy mới là một phủ. Nhưng nhà vua nghĩ ra phủ nào thì Phố Dài cũng giữ được các sắc lệnh. Lấy đoạn phố từ $n$ đến $n+1$, kể cả hai đầu. Đoạn này compact, nghĩa là, như ta đã biết ở chương về những chiếc vali, chỉ cần hữu hạn vùng cũ là phủ hết. Ta cắt mấy vùng ấy lại để chúng không vượt quá $n-1$ và $n+2$. Đoạn phố nào cũng làm như vậy. Khi đó quanh mỗi nhà chỉ có vùng của vài đoạn phố lấn vào, và mỗi đoạn chỉ góp hữu hạn vùng. Vậy Phố Dài là paracompact mà không compact. Ở một thành phố compact thì việc còn chóng hơn: ở đó cứ gạch bớt đến khi còn hữu hạn vùng là xong.

## Nhà số 2,3 thì ai làm?

Nhà $2{,}3$ có hai đội phụ trách, và đội nào cũng lịch sự nhường đội kia. Ông Nagata bèn lập một bảng phân công. Ở nhà số $n$, đội $n$ làm hết. Càng xa nhà ấy về hai phía thì phần việc của đội giảm đều, đến $n-1$ và $n+1$ thì còn $0$. Ở nhà $2{,}3$, đội $2$ làm $0{,}7$ phần việc, đội $3$ làm $0{,}3$, mọi đội khác làm $0$. Ở nhà nào các phần cũng cộng lại bằng $1$.

![Hình 4. Phần việc của các đội 1, 2, 3 và 4. Ở nhà 2,3 là 0,7 và 0,3, cộng lại bằng 1.](figs/04-vi.svg)

Một bảng như thế gọi là **phân hoạch đơn vị**. Mỗi phần việc là một bức tranh, tức là một hàm liên tục nhận giá trị trong $[0;\ 1]$. Có vô hạn bức tranh, vậy mà lần này không ai cần đến các trọng số $\frac12,\frac14,\frac18$. Mỗi nhà có một lân cận mà trong đó chỉ hữu hạn phần việc khác $0$, nên ở đấy ta cộng như ở trường. Bảng ấy dùng để làm gì? Giả sử trong vùng mình đội $2$ đòi trước mỗi cửa mười xô nước, còn đội $3$ đòi hai mươi. Vậy ở nhà $2{,}3$ sẽ có $0{,}7\cdot10+0{,}3\cdot20=13$ xô, và đi dọc phố thì số xô thay đổi dần, không nhảy vọt. Mỗi vùng đã có một quy tắc thì nhờ bảng này ta ghép được thành quy tắc cho cả thành phố. Trong thành phố paracompact và Hausdorff, phủ mở nào cũng có một bảng như vậy.

## Xếp hàng trước tòa thị chính

Phố Dài là một con phố nền nếp. Còn những thành phố mà các vùng cũ chồng chéo lung tung, và có khi nhiều đến mức không danh sách nào ghi hết thì sao? Giáo sư Abel đọc to một câu, ngắn so với điều câu ấy nói: thành phố nào có thước thì cũng paracompact. Đó là **định lý Stone**. Rồi ông mời các đội xếp hàng.

Hàng này phải xếp sao cho lấy ra nhóm đội nào thì trong nhóm cũng có một đội đứng đầu. (Đám đông lớn đến đâu cũng xếp được như thế, đó là nhờ tiên đề chọn. Tiên đề này nói: có bao nhiêu chiếc hộp cũng được, miễn không hộp nào rỗng, ta có thể lấy từ mỗi hộp một thứ, dù chẳng có quy tắc nào bảo lấy thứ gì.) Một ngôi nhà thuộc về đội đứng trước nhất trong hàng, trong số những đội có vùng cũ chứa nhà ấy. Giờ các đội làm việc theo từng vòng. Ở vòng $1$ một bước dài $\frac12$, ở vòng $2$ một bước dài $\frac14$, cứ mỗi vòng bước lại ngắn đi một nửa. Ở vòng $n$, mỗi đội tìm những nhà thuộc về mình, chưa vòng nào trước đó phục vụ, và quanh nhà còn *ba bước* về mọi phía vẫn thuộc vùng cũ của đội. Quanh mỗi nhà như thế, đội lấy quả cầu bán kính *một* bước. Tất cả quả cầu của đội trong vòng này gộp lại thành một vùng mới.

Trên Phố Dài ta xem được tận mắt. Các vùng cũ vẫn là $(-n;\ n)$, hàng xếp là $1,2,3,\dots$. Vậy các nhà ở giữa $-1$ và $1$ thuộc về đội $1$. Thuộc về đội $2$ là các nhà từ $1$ đến sát trước $2$, bên trái cũng vậy. Ở vòng đầu, ba bước dài $1{,}5$, mà trong vùng của đội mình thì chẳng nhà nào có chỗ rộng như vậy. Ở vòng $2$, ba bước dài $0{,}75$. Trong $(-1;\ 1)$, chỉ các nhà từ $-0{,}25$ đến $0{,}25$ có chỗ rộng chừng ấy. Đội $1$ chọn các nhà này, lấy quanh mỗi nhà một quả cầu $0{,}25$, thế là phục vụ từ $-0{,}5$ đến $0{,}5$. Ở vòng $3$, ba bước dài $0{,}375$, và các nhà đến $0{,}625$ đều đủ chỗ. Trong đó những nhà mới là từ $0{,}5$ đến $0{,}625$, mỗi nhà một quả cầu $0{,}125$, thế là đội phục vụ từ $0{,}375$ đến $0{,}75$. Bảng sau ghi đủ cả:

| Vòng | Bước | Đội 1 phục vụ | Đội 2 phục vụ, ở phía phải |
|---:|---:|---|---|
| 2 | 1/4 | từ $-0{,}5$ đến $0{,}5$ | từ $0{,}75$ đến $1{,}5$ |
| 3 | 1/8 | từ $0{,}375$ đến $0{,}75$, bên trái cũng vậy | từ $1{,}375$ đến $1{,}75$ |
| 4 | 1/16 | quanh $0{,}75$, bên trái cũng vậy | quanh $1{,}75$ |

![Hình 5. Các vòng trên nửa phải của Phố Dài. Trong mỗi vòng, vùng của các đội khác nhau đều cách nhau một quãng. Sau vòng 4 không còn sót nhà nào.](figs/05-vi.svg)

Vùng mới nào cũng nằm trong một vùng cũ, điều đó có sẵn trong luật. Cũng không nhà nào bị quên: quanh nhà ấy còn một khoảng nằm trong vùng cũ của đội mình, và đến một vòng nào đó thì ba bước ngắn hơn khoảng ấy. Khi đó nhà được một quả cầu, nếu trước đấy chưa ai phục vụ.

Thế sao lại không có đám đông? Lấy $c$ là nhà của một đội, và $c'$ là nhà của một đội đứng sau trong hàng, cả hai được chọn trong cùng một vòng. Mọi nơi cách $c$ chưa đến ba bước đều nằm trong vùng cũ của đội đứng trước. Mà $c'$ thì không nằm trong đó, nếu không thì $c'$ đã thuộc về đội đứng trước. Vậy $c$ và $c'$ cách nhau ít nhất ba bước. Mỗi quả cầu chỉ lấy đi một bước, nên ở giữa còn lại ít nhất một bước. Vậy với mỗi vòng, một lân cận đủ nhỏ của ngôi nhà chỉ gặp nhiều nhất một vùng mới của vòng ấy.

![Hình 6. Hai nhà của hai đội khác nhau trong cùng một vòng. Hai nhà cách nhau ba bước, mỗi quả cầu lấy đi một bước.](figs/06-vi.svg)

Vẫn còn vô hạn vòng. Nhưng nhà $x$ nào cũng được phục vụ ở một vòng nào đó, và cả một quả cầu nhỏ quanh $x$ cũng được phục vụ theo. Các vòng sau chỉ chọn những nhà ở ngoài quả cầu ấy, mà bước thì mỗi lúc một ngắn. Từ một vòng nào đó trở đi, chúng không với tới quanh $x$ được nữa. Vậy chỉ còn hữu hạn vòng. Với mỗi vòng ấy ta lại thu nhỏ lân cận của $x$ cho vừa, và cuối cùng nó gặp nhiều nhất một vùng của mỗi vòng. Cả ba sắc lệnh đều được giữ.

## Con đường đã đi

![Hình 7. Từ đám đông đến nền nếp mà thành phố nào có thước cũng có.](figs/07-vi.svg)

Nhà vua ưng các vùng mới đến nỗi cho đặt sắc lệnh thành thơ:

::: {.verse}
**Sắc lệnh để ngâm**

| Nhà nào cũng phải có người,
| Cửa nào cũng chỉ năm mười đội sang.
| Vùng xưa chồng chéo dọc ngang,
| Thì chia nhỏ lại, gọn gàng bên trong.
| Đội nào đứng trước thong dong,
| Đủ ba bước rộng, khoanh vòng một nơi.
| Vùng ai cũng cách vùng người,
| Nhà nhà yên giấc thảnh thơi đêm ngày.
:::

Oliver gỡ ba sắc lệnh khỏi tủ kính và bỏ vào hộp. Thành phố giữ được sắc lệnh thì phải có thước, cậu bảo, vì thành phố có thước thì giữ được sắc lệnh. Ông Nagata không nói gì, chỉ mở hộp diêm. Hai viên đá có chung mọi tập mở là một thành phố compact, nên cũng paracompact. Thế mà như ta đã thấy, chẳng có chiếc thước nào vừa với chúng. Mũi tên chỉ đi một chiều.

Còn Alice thì nghĩ đến anh bốc vác với những trọng số. Tranh của anh phải nằm trong một danh sách đánh số, không thế thì anh không mang nổi. Ở đây có khi số vùng nhiều hơn sức chứa của mọi danh sách, vậy mà trước mỗi cánh cửa vẫn chỉ có vài vùng. Có thước thì xếp được các vùng cho có nền nếp. Vậy phải thêm điều gì để từ các vùng có nền nếp, ta làm ra được chiếc thước?

## Bí mật toán học

> **Hữu hạn địa phương:** họ $(A_i)_{i\in I}$ các tập con của $X$ là hữu hạn địa phương nếu mỗi điểm có một lân cận chỉ cắt $A_i$ với hữu hạn chỉ số $i$.
>
> **Paracompact:** $X$ là paracompact nếu với mọi phủ mở $\mathcal U$ của $X$ có một phủ mở $\mathcal V$ hữu hạn địa phương và mịn hơn $\mathcal U$, nghĩa là mỗi $V\in\mathcal V$ nằm trong một $U\in\mathcal U$ nào đó.
>
> **Phân hoạch đơn vị:** trong không gian paracompact Hausdorff, với mỗi phủ mở $(U_i)_{i\in I}$ có các hàm liên tục $\varphi_i\colon X\to[0;\ 1]$ sao cho $\sum_i\varphi_i=1$. Các tập đóng $\overline{\{\varphi_i\ne0\}}$ hữu hạn địa phương, và tập thứ $i$ nằm trong $U_i$.
>
> **Định lý Stone:** mọi không gian khả metric đều paracompact.
>
> **Những điều đã biết khác:** mọi không gian compact đều paracompact, và mọi không gian paracompact Hausdorff đều chuẩn tắc (Dieudonné). Chỉ riêng tính paracompact thì chưa cho ta metric.

Tập $\{\varphi_i\ne0\}$ gồm mọi điểm mà tại đó hàm $\varphi_i$ khác $0$, còn dấu gạch ngang trên đầu là lấy thêm cả mép. Trong một họ, cùng một tập có thể có mặt hai lần, nên mỗi tập mang một tên $i$ lấy từ tập tên $I$. Có những cuốn sách đòi không gian paracompact phải là Hausdorff nữa.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phủ mở | Nhà nào cũng nằm trong một vùng | Biết chắc không ai bị quên |
| Hữu hạn địa phương | Đứng ở nhà nào nhìn gần cũng không thấy đám đông | Cộng và ghép vô hạn thứ mà không sợ |
| Phủ mịn hơn | Vùng mới nằm gọn trong vùng cũ | Lập lại nền nếp khi gạch bớt không ăn thua |
| Paracompact | Con phố giữ được sắc lệnh với mọi phủ | Làm việc với vô hạn vùng như thể chỉ có vài vùng |
| Phân hoạch đơn vị | Người này làm 0,7, người kia làm 0,3 | Ghép quy tắc của các vùng thành một quy tắc cho cả thành phố |
| Định lý Stone | Rộng ba bước, quả cầu một bước | Biết rằng thành phố nào có thước cũng paracompact |

## Thử nghĩ xem

1. Trên Phố Dài, cho mỗi nhà có số nguyên $n$ một vùng từ $n-2$ đến $n+2$. Bao nhiêu vùng chứa nhà số $0$, bao nhiêu vùng chứa nhà $0{,}5$? Họ này có hữu hạn địa phương không?
2. Trong một thành phố, mỗi nơi ở một mình trong một tập mở, và có vô số nơi. Vì sao thành phố ấy paracompact?
3. Trong các vòng của đội cứu hỏa, giả sử quả cầu có bán kính hai bước, còn chỗ rộng quanh nhà vẫn là ba bước. Lập luận hỏng ở chỗ nào?

::: {.answers}
**Lời giải.** 1. Nhà số $0$ nằm trong các vùng với $n=-1,0,1$, vậy là ba vùng. Nhà $0{,}5$ nằm trong các vùng với $n=-1,0,1,2$, vậy là bốn. Họ này hữu hạn địa phương, vì chừa mỗi bên nhà một khoảng $0{,}5$ thì nhiều nhất năm vùng lấn vào. 2. Cho mỗi nơi một vùng riêng chỉ chứa nơi ấy. Vùng nào cũng nằm trong một vùng cũ, và lân cận chỉ gồm chính nơi ấy thì có đúng một vùng lấn vào. 3. Hai nhà của hai đội khác nhau cách nhau ít nhất ba bước, mà hai quả cầu lấy đi bốn bước. Vậy hai quả cầu có thể chạm nhau, và giữa các vùng trong cùng một vòng không còn quãng cách nào nữa.
:::

## Ghi chú lịch sử

**Từ chứng minh dài đến một trang giấy.** Năm 1948, Arthur Stone chứng minh rằng mọi không gian metric đều paracompact, trong một bài báo sáu trang. Năm 1969, Mary Ellen Rudin công bố một chứng minh mới, gói gọn trong một trang. Đó chính là các vòng mà những đội cứu hỏa vừa đi. Bà Rudin quê ở Leakey, bang Texas. Đến năm 1971 bà vẫn giữ chức giảng viên, rồi được phong thẳng lên giáo sư. Nói về cách làm việc của mình, bà bảo bà chưa bao giờ thấy phiền khi nằm làm toán trên chiếc ghế dài giữa phòng khách, mặc cho lũ con leo trèo khắp người.

**Xếp hàng không miễn phí.** Các chứng minh của Stone và của Rudin xếp các vùng thành hàng, và muốn vậy phải dùng tiên đề chọn. Dùng cho tiện thôi chăng? Không: năm 1998, Good, Tree và Watson đã chứng minh rằng thiếu nó thì không xong. Họ bỏ tiên đề chọn ra khỏi các tiên đề quen dùng của lý thuyết tập hợp. Khi đó không suy ra được định lý Stone, dù có thêm một dạng yếu cho phép chọn lần lượt từng cái một. Năm 2020, Samuel Corson chứng minh điều tương tự với một tiên đề yếu khác. Vậy điều ta chỉ nhắc trong ngoặc đơn lúc xếp hàng lại là thứ định lý không thể thiếu.

*Nguồn: A. H. Stone, "Paracompactness and product spaces", Bulletin of the AMS 54 (1948). M. E. Rudin, "A new proof that metric spaces are paracompact", Proceedings of the AMS 20 (1969). J. J. O'Connor và E. F. Robertson, "Mary Ellen Rudin", MacTutor. C. Good, I. J. Tree và W. S. Watson, "On Stone's theorem and the axiom of choice", Proceedings of the AMS 126 (1998), theo lời thuật của S. M. Corson, "The independence of Stone's theorem from the Boolean prime ideal theorem", arXiv:2001.06513 (2020).*
