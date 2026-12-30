---
title: Cây bút phát điên
form: 2
quote: "Nếu cây bút bắt đầu rên ư ử, xin rời khỏi phòng. Nếu nó cất tiếng hát, xin rời khỏi nhà."
by: "Sách hướng dẫn đi kèm cây bút mới, trang 31"
---

Cây bút mới được gửi tới cùng một cuốn sách hướng dẫn bốn mươi trang, trong đó ba mươi chín trang là lời cảnh báo. Đó là một cây bút hoàn hảo, chẳng cần ai cầm. Người ta viết một quy tắc lên tấm thẻ, đút thẻ vào khe, thế là bút vẽ đúng những gì quy tắc nói, không sót điểm nào, cho mọi thời điểm từ $0$ đến $1$.

"Hàm số tức là đường cong," Oliver vừa nói vừa xoa tay. "Vậy thì cho xin vài đường cong nào." Cậu thử $t^2$ và được một đường rất đẹp. Cậu thử giá thuê thuyền và được một cái cầu thang.

Nhưng trong căn phòng thứ ba của bảo tàng vẫn còn trống một chiếc đinh, và ông Gelsoth chưa quên câu hỏi của mình. Có đường cong nào chỗ nào cũng đứt không? Alice nhìn tấm thẻ và nghĩ: thẻ đâu có đòi đường cong. Thẻ chỉ cần một quy tắc cho biết mỗi thời điểm ứng với một độ cao. Cô viết: *Độ cao $1$ nếu thời điểm là phân số của hai số nguyên. Độ cao $0$ nếu không phải.* Rồi cô đút thẻ vào khe, và cây bút bắt đầu rên ư ử.

## Hai chai mực

Bút lao lên lao xuống nhanh đến nỗi chỉ còn thấy một làn sương xanh. Nó uống cạn một chai mực, rồi cạn luôn chai thứ hai. Khi sương tan, trên giấy là hai đường thẳng, một ở dưới, một ở trên.

![Hình 1. Cây bút mới, hai chai mực đã cạn và tờ giấy. Trông như hai đường thẳng, mà chỉ là một hàm số. Ở đây chỉ vẽ được một ít điểm của nó.](figs/01-vi.svg)

Oliver thất vọng. Tốn ngần ấy mực mà được có hai đường! Vả lại hàm số đâu được có hai độ cao cùng một lúc. Mà đúng là nó không có. Mỗi thời điểm chỉ có một điểm, hoặc ở trên, hoặc ở dưới. Cả hai đường đều đầy lỗ hổng, mỗi lỗ chỉ rộng đúng một điểm, và chỗ nào đường này hổng thì đường kia có điểm.

| Thời điểm $t$ | Có phải phân số không? | Độ cao $D(t)$ |
|---|---|---:|
| $\frac12$ | có | 1 |
| $0{,}7071$ | có, $\frac{7071}{10000}$ | 1 |
| $\frac{\sqrt2}2\approx0{,}70711$ | không | 0 |
| $\frac{\sqrt2}{1000}$ | không | 0 |
| $\frac{17}{1000}$ | có | 1 |

Hai loại ấy trộn vào nhau kỹ đến mức nào? Bạn hãy lấy một khoảng bất kỳ, chẳng hạn từ $0{,}3$ đến $0{,}301$. Ta xuất phát từ $0$ và đi từng bước dài $\frac1{1001}$. Bước này ngắn hơn khoảng, nên thế nào cũng có một bước rơi vào trong, và chỗ rơi là một phân số. Giờ ta lại xuất phát từ $0$ và đi từng bước dài $\frac{\sqrt2}{2000}$. Bước này cũng ngắn hơn khoảng. Rời điểm xuất phát rồi thì không bước nào rơi trúng phân số, vì nếu trúng thì chính $\sqrt2$ cũng là phân số, mà nó thì không phải. (Ta đã thấy điều này ở Chương 1, truyện "Bến đò không có vạch".) Khoảng nhỏ hơn thì ta bước ngắn hơn. Vậy **khoảng nào cũng chứa thời điểm của cả hai loại**, dù khoảng có nhỏ đến đâu.

Đến đây thì ván cược nào cũng thua. Giả sử có người bảo giới hạn tại một chỗ nào đó là $L$. Ta nêu sai số $\frac12$. Trong mọi khoảng đều có điểm ở độ cao $1$ và điểm ở độ cao $0$. Nếu $L$ cách cả hai chưa tới $\frac12$, thì $0$ và $1$ phải cách nhau chưa tới $1$. Thế nên không chỗ nào có giới hạn. Giới hạn một bên cũng không có nốt, vì nửa bên phải của một khoảng cũng là một khoảng, và trong đó cũng có đủ hai loại. Đường này đứt khắp nơi, và chỗ đứt nào cũng thuộc loại thứ ba.

Ông Gelsoth treo nó lên chiếc đinh còn trống. Ông lùi lại mấy bước. Từ chỗ ấy nhìn lên thì chỉ là hai đường thẳng, và khách tham quan hỏi vì sao thứ này lại nằm trong bảo tàng.

::: {.verse}
**Lời cây bút**

| "Lên đi!" rồi lại "Xuống ngay!"
|     Giữa hai lần xuống lại đầy lần lên.
| Vẽ đồi, vẽ mái nhà bên,
|     Vẽ bao nhiêu sóng vẫn liền một dòng.
|
| Hôm nay, thưa bác, thưa ông,
|     Hai chai mực cạn mà trông ra gì?
| Người xem chỉ bảo: "Lạ chi,
|     Hai đường kẻ thước, thế thì treo chơi!"
:::

## Một chỗ yên tĩnh

Có dỗ được một kẻ như thế không? Alice viết tấm thẻ thứ hai: *Độ cao $t$ nếu thời điểm là phân số. Độ cao $0$ nếu không phải.* Đó là quy tắc thứ nhất đem nhân với $t$. Bây giờ đường trên nằm nghiêng, và tại $0$ thì nó hạ xuống gặp đường dưới.

![Hình 2. Quy tắc thứ nhất nhân với thời điểm. Hai đường chỉ gặp nhau tại 0.](figs/02-vi.svg)

Tại $0$ giá trị là $0$. Mọi giá trị khác đều nằm giữa đường ở độ cao $0$ và đường $t$. Hai đường ấy như hai bờ của một con lạch, và hai bờ gặp nhau tại $0$. Theo quy tắc kẹp, giới hạn ở đó bằng $0$, nên hàm số liên tục tại $0$. Ở mọi chỗ khác, khoảng nào cũng vẫn có hai độ cao, và không có giới hạn. Vậy một hàm số có thể liên tục tại đúng một chỗ, ngoài ra không còn chỗ nào nữa. Nghe thì lạ, nhưng ván cược xưa nay vẫn chơi tại từng chỗ một.

## Mưa điểm

Bây giờ Oliver muốn tự tay viết một tấm thẻ. Phân số nào cũng viết được ở dạng tối giản $\frac pq$, tức là tử và mẫu không còn ước chung nào ngoài $1$. Cứ cho phân số ấy đứng ở độ cao $\frac1q$. Mọi thời điểm khác ở lại độ cao $0$.

Vậy $\frac12$ đứng ở $\frac12$, cả $\frac13$ lẫn $\frac23$ đứng ở $\frac13$, còn $\frac7{10}$ đứng ở $\frac1{10}$. Hai số $0=\frac01$ và $1=\frac11$ đứng ở $1$. Cây bút rên ư ử, nhưng không hát. Trên giấy hiện ra một cơn mưa những dấu chấm, một cơn mưa điểm. Trên cao có mấy giọt to, càng xuống dưới giọt càng nhiều và càng nhỏ.

![Hình 3. Mưa điểm. Mỗi phân số treo ở độ cao một chia cho mẫu số của nó, ở đây vẽ đến mẫu số 60. Mọi thời điểm khác đứng ở độ cao 0, các điểm ấy không vẽ.](figs/03-vi.svg)

"Đứt khắp nơi," Oliver nói, vẻ rất hài lòng. Giữa ngần ấy giọt thì lấy đâu ra chỗ yên tĩnh?

Alice đếm các giọt, bắt đầu từ trên cao.

| Độ cao | Các phân số từ 0 đến 1 | Có mấy giọt |
|---:|---|---:|
| 1 | $0;\ 1$ | 2 |
| 1/2 | $\frac12$ | 1 |
| 1/3 | $\frac13;\ \frac23$ | 2 |
| 1/4 | $\frac14;\ \frac34$ | 2 |
| 1/5 | $\frac15;\ \frac25;\ \frac35;\ \frac45$ | 4 |

Có mười một giọt cao từ $\frac15$ trở lên. Phân số thì vô hạn, nhưng từ mỗi độ cao trở lên chỉ có hữu hạn giọt, vì chỉ có hữu hạn mẫu số, và mỗi mẫu số chỉ đi với vài tử số.

Giờ ta chơi ván cược tại một thời điểm không phải phân số, chẳng hạn $a=\frac{\sqrt2}2$, vào khoảng $0{,}7071$. Giá trị ở đó là $0$. Ông Gelsoth nêu sai số $\frac15$. Chỉ mười một giọt lớn kia mới phá được ván này. Giọt gần nhất treo trên $\frac23$, cách chừng $0{,}0404$. Alice bèn nêu $0{,}04$, và trong khoảng của cô mọi điểm đều thấp hơn $\frac15$.

![Hình 4. Ván cược tại một nửa căn bậc hai của 2. Mười một giọt quá cao đều nằm ngoài khoảng. Trong các điểm ở độ cao 0, hình chỉ vẽ điểm tại chính chỗ đang xét.](figs/04-vi.svg)

| Sai số | Số giọt quá cao | Giọt gần nhất | Alice nêu |
|---:|---:|---:|---:|
| 1/5 | 11 | 2/3, cách 0,0404 | 0,04 |
| 1/10 | 33 | 7/10, cách 0,0071 | 0,007 |
| 1/100 | 3045 | 70/99, cách 0,000036 | 0,00003 |

Lần nào cũng làm được như vậy. Với sai số $\varepsilon$, ta lấy mọi phân số có $\frac1q\ge\varepsilon$. Từ $0$ đến $1$ chỉ có hữu hạn phân số như thế. Trong số đó, không kể chính $a$, có một phân số gần $a$ nhất, và ta cho khoảng dừng lại trước nó. **Vậy giới hạn của cơn mưa là $0$ tại mọi chỗ.** Tại một thời điểm không phải phân số, giá trị cũng là $0$. Ở đó hàm số liên tục. Tại một phân số, giá trị là $\frac1q$, khác $0$. Ở đó hàm số bị đứt, và là chỗ đứt bỏ được.

Thế là Oliver đúng ở các phân số và sai ở mọi chỗ còn lại. Hàm số liên tục tại $\frac{\sqrt2}2$, vậy mà gần chỗ ấy bao nhiêu tùy thích vẫn có chỗ đứt. Cậu lại đi lấy bút lông, định chấm cho mỗi phân số một giọt mực. Xong trang đầu của bản danh sách, cậu cất bút lông đi và tuyên bố rằng về nguyên tắc thì thế là xong.

Thế có hàm số nào liên tục tại mọi phân số và đứt tại mọi thời điểm khác không? Không, không có hàm số nào như vậy, nhưng phép chứng minh cần nhiều hơn những gì ta có ở đây.

## Cây bút nói được gì và không nói được gì

Nhiều người hình dung thế này: đường cong liên tục là đường vẽ được mà không nhấc bút. Nhưng cơn mưa điểm liên tục tại rất nhiều chỗ, mà không bàn tay nào vẽ nổi dù chỉ một mẩu ngắn của nó. Hai tờ giấy cũ còn cho thấy thêm.

![Hình 5. Bên trái là một hàm số liên tục mà không bàn tay nào vẽ được đến cuối. Bên phải là một hàm số liên tục cần hai nét bút.](figs/05-vi.svg)

Tờ thứ nhất là tờ giấy có những con sóng mệt. Càng gần giữa trưa, nước lên xuống càng nhanh, nhưng sóng thấp dần giữa hai bờ, và ta cho giá trị đúng trưa là $240$. Theo quy tắc kẹp, hàm số liên tục tại lúc đúng trưa. Trước giữa trưa có vô hạn con sóng. Các đỉnh sóng và đáy sóng cách mực giữa ít nhất $\frac{20}3$, $\frac{20}5$, $\frac{20}7$ xen-ti-mét, và cứ thế tiếp tục. Ta cộng các quãng ấy lại. Cả $\frac{20}5$ lẫn $\frac{20}7$ đều lớn hơn $\frac{20}8$, tức là hơn $2{,}5$. Cộng lại được hơn $5$. Bốn quãng kế tiếp, từ $\frac{20}9$ đến $\frac{20}{15}$, quãng nào cũng lớn hơn $\frac{20}{16}$, tức là hơn $1{,}25$. Cộng lại cũng được hơn $5$. Tám quãng sau đó lại cho hơn $5$, và cứ như vậy mãi. Vậy trong giờ cuối cùng cây bút phải đi một quãng dài vô tận: bạn nêu bao nhiêu xen-ti-mét, quãng ấy cũng dài hơn. Đường cong thì liên tục, mà chẳng bàn tay nào vẽ được đến cuối.

Tờ thứ hai là $\frac1t$, với mọi $t$ khác $0$. Nó cần hai nét, tức là phải nhấc bút. Nhưng ta chỉ hỏi về tính liên tục ở nơi hàm số có giá trị. Tại mỗi nơi như thế, $\frac1t$ đều liên tục theo quy tắc của thương. Tại $0$ thì chẳng có gì để mà đứt. Ta nhấc bút vì tập xác định có một chỗ trống.

| Quy tắc | Liên tục tại | Có vẽ được không? |
|---|---|---|
| Phân số: cao 1. Còn lại: cao 0 | không chỗ nào | không, trông như hai đường thẳng |
| Phân số: cao $t$. Còn lại: cao 0 | chỉ tại 0 | không |
| Mưa điểm | mọi thời điểm không phải phân số | không |
| Sóng mệt, đúng trưa là 240 | mọi chỗ | không vẽ được đến cuối |
| $1/t$ | mọi chỗ của tập xác định | được, với hai nét |

Vậy hình ảnh cây bút không nhấc lên giúp ta dễ hình dung, nhưng đừng nhờ nó phân xử. Khi còn ngờ, hãy hỏi ván cược, với $\varepsilon$ và $\delta$, tại từng chỗ một.

Người ta giữ những của lạ này để làm gì? Để thử. Câu khẳng định nào về hàm số mà chỉ đúng với những đường vẽ được thì gặp mưa điểm là sập ngay. Còn một lời cảnh báo nữa: cỗ máy nào tính với một số cố định các chữ số thập phân thì chỉ biết phân số. Bạn cứ hỏi cỗ máy tính bằng đồng của ông Gelsoth về tấm thẻ đầu tiên, lần nào nó cũng trả lời là $1$. Nó tưởng đường cong điên kia là một đường thẳng nằm trên cao.

## Con đường đã đi

![Hình 6. Cách thử một quy tắc mà không ai vẽ được. Đọc quy tắc trước, rồi hỏi ba câu tại chỗ đang xét.](figs/06-vi.svg)

Tấm thẻ là của Oliver, nên cậu được viết bài thơ để lồng vào khung.

::: {.verse}
**Mưa điểm**

| Phần hai treo cao tít,
|     Phần ba thấp hơn rồi.
| Phần trăm giọt nhỏ nhít,
|     Li ti như bụi rơi.
|
| Đứng đâu thì cũng được,
|     Đừng đếm giọt trên đầu.
| Khép khoảng vào vài bước,
|     Giọt cao còn thấy đâu!
:::

Khuya hôm ấy có người giở tới trang cuối của cuốn sách hướng dẫn. Đó là trang duy nhất không có lời cảnh báo nào. *Bây giờ hãy cho bút vẽ một thứ gì êm ả*, trang ấy viết. Alice bèn xin con đường đi từ ngôi làng ở độ cao $800$ mét lên đèo $1300$ mét, không có một bước nhảy nào. Chẳng ai đứng xem. Nhưng ra tới cửa thì cô dừng lại. Nếu không thể dựa vào hình vẽ, thì làm sao biết chắc con đường như thế có lúc đi qua độ cao $1000$ mét?

## Bí mật toán học

> Hàm số của tấm thẻ thứ nhất và thứ ba, với $x$ là số thực (tấm thứ hai là $x\,D(x)$):
>
> $$\begin{gathered}D(x)=\begin{cases}1&x\text{ hữu tỉ}\\0&x\text{ vô tỉ}\end{cases}\\T(x)=\begin{cases}\frac1q&x=\frac pq\text{ tối giản, }q\ge1\\0&x\text{ vô tỉ}\end{cases}\end{gathered}$$
>
> - $D$, tức **hàm Dirichlet**, không có giới hạn tại bất kỳ điểm nào và không liên tục tại điểm nào.
> - $x\,D(x)$ liên tục tại $0$ và gián đoạn tại mọi điểm khác.
> - $T$, tức **hàm Thomae**, có giới hạn $0$ tại mọi điểm. Hàm này liên tục tại mỗi số vô tỉ và có gián đoạn bỏ được tại mỗi số hữu tỉ.
>
> **Vì sao giới hạn của $T$ bằng $0$:** cho $\varepsilon>0$. Trong khoảng từ $a-1$ đến $a+1$ chỉ có hữu hạn phân số $\frac pq$ với $\frac1q\ge\varepsilon$. Gọi $\delta\le1$ là khoảng cách từ $a$ đến phân số gần nhất trong số đó mà khác $a$. Khi đó
>
> $$0<|x-a|<\delta\quad\Rightarrow\quad0\le T(x)<\varepsilon$$

Cách đọc các ký hiệu: số hữu tỉ là phân số của hai số nguyên, số vô tỉ là mọi số thực còn lại. Dấu ngoặc nhọn liệt kê hai trường hợp của một quy tắc, bên cạnh mỗi giá trị là điều kiện của nó. Mũi tên $\Rightarrow$ đọc là "thì". Nếu trong khoảng không có phân số nào như vậy, ta lấy $\delta=1$. Những con sóng mệt, nếu bỏ qua tỉ lệ, chính là hàm số $x\sin\frac1x$ với giá trị $0$ tại $0$. Hàm này nằm giữa $-|x|$ và $|x|$, nên liên tục tại $0$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hàm số là một quy tắc | Tấm thẻ trong khe | Không đòi phải có hình vẽ |
| Đứt khắp nơi | Hai đường đầy lỗ hổng | Biết mọi chuyện có thể tệ đến đâu |
| Liên tục tại một chỗ | Hai đường gặp nhau tại 0 | Thấy liên tục là chuyện của từng chỗ |
| Mưa điểm | Ít giọt ở trên mỗi độ cao | Tìm khoảng bằng cách đếm giọt cao |
| Giới hạn của cây bút | Sóng không dứt, hai nét bút | Tin ván cược hơn tin hình vẽ |
| Số trong máy | Một đường thẳng trên cao | Nhớ rằng máy chỉ thấy phân số |

## Thử nghĩ xem

1. Trong cơn mưa điểm, $0{,}75$, $\frac69$ và $\sqrt2-1$ ở độ cao nào?
2. Alice đứng tại $\frac12$, ông Gelsoth nêu $\frac15$. Những giọt nào quá cao, và cô có thể nêu khoảng nào cho giới hạn $0$?
3. Một tấm thẻ ghi: *Độ cao $t^2$ nếu thời điểm là phân số, còn lại độ cao $0$*. Hàm số này liên tục ở đâu?

::: {.answers}
**Lời giải.** 1. $0{,}75=\frac34$ treo ở $\frac14$, còn $\frac69=\frac23$ treo ở $\frac13$. Số $\sqrt2-1$ không phải phân số nên có độ cao $0$. 2. Mười một giọt có mẫu số không quá $5$. Khi hỏi về giới hạn, ta không xét chính chỗ $\frac12$. Trong các giọt còn lại, gần nhất là $\frac25$ và $\frac35$, cách $0{,}1$. Vậy cô nêu $0{,}1$. 3. Chỉ tại $0$. Ở đó hàm số nằm giữa $0$ và $t^2$. Tại mọi chỗ $a$ khác, khoảng nào cũng có độ cao gần $a^2$ và có độ cao $0$.
:::

## Ghi chú lịch sử

**Hàm số đầu tiên không có hình.** Nửa đầu thế kỷ 19, nhiều nhà toán học vẫn coi hàm số là một công thức, hoặc một đường cong mà tay người vẽ được. Peter Gustav Lejeune Dirichlet hiểu từ này rộng hơn: mỗi $x$ ứng với một giá trị, và không cần có công thức chung nào. Ông đưa ra ví dụ về một quy tắc nhận một giá trị tại mọi số hữu tỉ và một giá trị khác tại mọi số vô tỉ. Hàm này gián đoạn tại mọi điểm. Nó không dùng để tính toán gì cả. Nó cho thấy hai chữ "hàm số" rộng đến chừng nào.

*Nguồn: J. J. O'Connor và E. F. Robertson, "The function concept", MacTutor, University of St Andrews.*
