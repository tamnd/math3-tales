---
title: Con hải âu luôn quay lại
form: 2
quote: "Tôi để đĩa bên trái thì nó sang phải. Tôi để bên phải thì nó lao vào cái mũ của tôi."
by: "Ông Kolumm, tay vẫn còn bưng đĩa"
---

Thứ Hai con hải âu cướp mất cái bánh mì kẹp của ông Kolumm, thứ Ba nó cướp cái nữa, và thứ Tư ông mua một đĩa cá. Hải âu mà thấy cá ở ngay gần thì sẽ để yên cho cái bánh. Đĩa chỉ có một cái đinh vít. Vặn vào chỗ nào trên tường thì đĩa nằm luôn chỗ ấy. Vấn đề là gắn ở đâu.

Con hải âu sống phía trên âu thứ sáu. Bức tường ở đó dài bốn mét, chính giữa có một cây đèn. Mỗi giờ chuông lại làm nó giật mình bay lên, rồi nó đáp xuống một chỗ khác trên tường. Ông Kolumm đã ghi thành danh sách. Danh sách ấy là một dãy số, như các vạch phấn ở âu thứ nhất: mỗi hồi chuông một số, và không có hồi cuối. Ông đo bằng mét, tính từ cây đèn: sang phải là số dương, sang trái là số âm.

| Hồi chuông $n$ | Chỗ đậu $a_n$ (m) | Phía |
|---:|---:|---|
| 1 | −1,500 | trái |
| 2 | 1,000 | phải |
| 3 | −0,833 | trái |
| 4 | 0,750 | phải |
| 5 | −0,700 | trái |
| 6 | 0,667 | phải |
| 7 | −0,643 | trái |

Hồi ấy con hải âu có quy tắc hẳn hoi. Hồi chuông lẻ nó đậu bên trái, hồi chuông chẵn nó đậu bên phải, và lần nào cũng cách cây đèn $\frac12+\frac1n$ mét. Danh sách này không dừng ở đâu cả, con chim cứ bay qua bay lại. Có vẻ như chẳng có chỗ nào cho cái đĩa. Nhưng ông Kolumm có đòi con chim ở yên đâu. Ông chỉ mong nó *hết lần này đến lần khác* quay về gần cái đĩa, dù muộn đến mấy.

![Hình 1. Bức tường ở âu thứ sáu, cây đèn ở giữa, và chỗ đậu của mười hồi chuông đầu tiên. Từ hồi 7 đến hồi 10, chim đậu sát các chỗ của hồi 5 và hồi 6 nên tranh không ghi số.](figs/01-vi.svg)

## Những dòng được giữ lại

Ông Kolumm lấy thước gạch bỏ hết các hồi chuông chẵn. Phần còn lại thì nền nếp hẳn.

| Dòng thứ $k$ còn lại | Hồi chuông $n_k$ | Chỗ đậu (m) | Cách $-\frac12$ (m) |
|---:|---:|---:|---:|
| 1 | 1 | −1,500 | 1 |
| 2 | 3 | −0,833 | 1/3 |
| 3 | 5 | −0,700 | 1/5 |
| 4 | 7 | −0,643 | 1/7 |
| $k$ | $2k-1$ | | $\frac1{2k-1}$ |

Một danh sách như thế gọi là **dãy con**. Ta gạch bao nhiêu dòng cũng được, miễn là còn lại vô hạn dòng. Thứ tự giữ nguyên, và không dòng nào được dùng hai lần. Ký hiệu nhỏ $n_k$ là số của hồi chuông nằm ở dòng thứ $k$ trong phần còn lại. Ở đây $n_1=1$, $n_2=3$, $n_3=5$. Còn $a_2,a_1,a_3,\ldots$ không phải là dãy con, vì đã đổi thứ tự. Danh sách $a_1,a_1,a_2,a_2,\ldots$ cũng không.

Các hồi chuông lẻ tiến đến $-\frac12$, các hồi chuông chẵn tiến đến $\frac12$. Đĩa có thể gắn cách cây đèn nửa mét về bên trái. Gắn cách nửa mét về bên phải cũng tốt như vậy. Con hải âu không bao giờ đậu *đúng* vào một trong hai chỗ ấy. Nó chỉ đến gần, rồi lần sau gần hơn.

"Thì mua thêm một cái đĩa nữa," Oliver nói. Cả buổi sáng hôm đó không ai nói được câu nào hay hơn. Một danh sách có thể có hai chỗ như vậy, hoặc nhiều hơn nữa, và mỗi chỗ một cái đĩa là một kế hoạch rất ổn.

![Hình 2. Vẫn những chỗ đậu ấy, xếp theo hồi chuông, phía phải vẽ lên trên. Các dòng được giữ, màu cam, tiến đến −½, các dòng kia tiến đến ½.](figs/02-vi.svg)

::: {.verse}
**Ông Kolumm và cái đĩa**

| Đĩa vừa để ở bên này,
| Chim nghe chuông điểm, vụt bay mất rồi.
| Ông bưng đĩa chạy tới nơi,
| Chim quay bên cũ, đậu chơi một mình.
| Thôi thì đĩa cứ đứng rình:
| Chuông kêu, chim lại thình lình dừng chân.
| Bay đi rồi lại bao lần,
| Lần sau đậu lại càng gần đĩa hơn.
:::

## Hai chỗ thì không có giới hạn

Có hai chỗ như vậy là đã chứng minh được một điều. Giả sử cả danh sách hội tụ đến $L$. Bạn nói phải gần bao nhiêu, thì từ một hồi chuông $N$ trở đi mọi chỗ đậu đều gần $L$ đến mức ấy. Bây giờ ta gạch bớt dòng. Dòng thứ hai còn lại sớm nhất cũng là hồi $2$, dòng thứ ba sớm nhất cũng là hồi $3$, dòng thứ $k$ sớm nhất cũng là hồi $k$. Vì thế từ dòng thứ $N$ trở đi, mọi chỗ đậu còn lại đều thuộc hồi $N$ hoặc các hồi sau đó, và cũng gần $L$ đến mức ấy.

*Dãy con của một dãy hội tụ thì tiến đến cùng giới hạn đó.* Danh sách của con hải âu lại có hai dãy con tiến đến hai chỗ khác nhau. Do đó cả danh sách không có giới hạn. Muốn chỉ ra nhanh rằng một dãy không dừng lại ở đâu, ta có cách này: tìm trong đó hai dãy con tiến đến hai chỗ khác nhau.

## Con hải âu không theo quy tắc

Sang thứ Năm thì quy tắc biến mất. Con hải âu đậu bên trái, lại bên trái, rồi gần cây đèn, rồi tít đầu tường, và chẳng ai đoán được lần sau. Chỉ có một điều chắc chắn: nó không rời bức tường. Danh sách **bị chặn**, mọi số trong đó đều nằm giữa $-2$ và $2$.

Còn có chỗ nào cho cái đĩa không? Ai cũng muốn nói rằng với con chim như thế thì đừng trông mong gì. Giáo sư Abel cầm viên phấn, vạch một đường ngay giữa tường.

Con hải âu đậu vô hạn lần ở nửa nào? Có khi ở cả hai nửa. Nhưng ít ra cũng phải có một nửa. Nếu nó chỉ đến nửa trái $300$ lần và nửa phải năm triệu lần, thì tất cả có năm triệu ba trăm lần đậu, đến đó là danh sách hết. Mà danh sách này không hết. *Có ít nhất một nửa được đậu vô hạn lần.* Ta lấy nửa ấy.

Nửa ấy dài hai mét. Lại chia đôi, và cũng vì lẽ đó, một trong hai phần được đậu vô hạn lần. Lấy phần ấy, chia tiếp. Đoạn sau bao giờ cũng ngắn bằng nửa đoạn trước, và bao giờ cũng được đậu vô hạn lần.

| Đã chia mấy lần | Độ dài của đoạn | Số lần đậu trong đoạn |
|---:|---:|---|
| 0 | 4 m | vô hạn |
| 1 | 2 m | vô hạn |
| 2 | 1 m | vô hạn |
| 5 | 12,5 cm | vô hạn |
| 10 | khoảng 4 mm | vô hạn |

Đoạn nào cũng nằm trong đoạn trước nó, và độ dài tiến đến $0$. Mỗi đoạn đều tính cả hai đầu, và $[a,b]$ là đoạn từ $a$ đến $b$ kể cả $a$ và $b$. Chương 1 đã kể chuyện gì xảy ra khi ấy: đây là một dãy đoạn lồng nhau, và các đoạn như vậy có chung một số, bởi trục số không có kẽ hở. Gọi số ấy là $x$. Đĩa cá gắn vào đó.

Để kiểm tra cách này, ta thử với danh sách của thứ Tư, vì ở đó đã biết đáp số. Trên bức tường ấy nửa nào cũng được đậu vô hạn lần. Gặp trường hợp như thế thì lấy nửa nào cũng được, và ở đây ta luôn lấy nửa bên trái.

![Hình 3. Bức tường hôm thứ Tư, chia năm lần. Đoạn màu cam luôn được đậu vô hạn lần và khép dần vào −½. Bên phải ghi hồi chuông được chọn.](figs/03-vi.svg)

Các đoạn lần lượt là $[-2,0]$, $[-1,0]$, rồi $\left[-1,-\frac12\right]$, và khép dần vào $-\frac12$. Nếu ngay lần chia đầu ta lấy nửa bên phải thì các đoạn khép vào $\frac12$. Chỗ ta tìm được có thể chỉ là một trong nhiều chỗ.

Giờ chỉ còn thiếu dãy con, và ta chọn từng chỗ đậu một. Trong đoạn thứ nhất lấy một chỗ đậu tùy ý, chẳng hạn ở hồi chuông $1$. Trong đoạn thứ hai lấy một chỗ đậu ở hồi *muộn hơn*. Chắc chắn có, vì đoạn ấy được đậu vô hạn lần, mà từ đầu đến giờ chuông mới điểm một số hữu hạn lần. Sang đoạn thứ ba lại lấy một hồi muộn hơn nữa, rồi tiếp tục. Với danh sách của thứ Tư, có thể chọn được các hồi $1,3,5,7,9$. Chỗ đậu chọn ở lần thứ $k$ là $a_{n_k}$, nằm trong đoạn có được sau $k$ lần chia. Số $x$ cũng nằm trong đoạn ấy, mà đoạn ấy dài $4$ mét chia cho $2^k$. Vì thế

$$|a_{n_k}-x|\le\frac4{2^k},$$

và vế phải tiến đến $0$. Trong suốt lập luận này không chỗ nào cần đến quy tắc bay. Con hải âu ở lại trên tường là đủ.

Đó là **định lý Bolzano-Weierstrass**: mọi dãy bị chặn đều có một dãy con hội tụ.

## Nửa nào?

Ông Kolumm đứng nghe, một tay bưng đĩa, tay kia cầm tua vít. Ông bước đến chỗ vạch phấn. "Nửa nào?"

Ít nhất một trong hai nửa, Giáo sư đáp.

Ông Kolumm hỏi lại: *nửa nào*?

Nhìn danh sách thì không biết được. Một trăm lần đậu bên trái chẳng cho biết gì về những hồi chuông chưa điểm. Chứng minh cho thấy trong hai nửa có một nửa dùng được. Nhưng tìm ra nửa ấy bằng cách nào thì chứng minh không nói. Với con hải âu hôm thứ Tư, ta biết quy tắc nên quyết định được. Với con hải âu hôm thứ Năm, ngồi canh bao lâu cũng không đủ. Có một chỗ như thế, mà không ai chỉ tay vào được. Trong lúc mọi người giảng giải cho ông Kolumm, con hải âu đã ăn hết cá.

![Hình 4. Thứ Năm: bốn mươi lần đậu không theo quy tắc. Nửa nào cũng đã có nhiều, nhưng nhìn vậy không biết nửa nào sẽ được đậu vô hạn lần.](figs/04-vi.svg)

::: {.verse}
**Nửa nào?**

| Cắt đôi bức tường nhé,
| Nửa nào chim về chơi?
| Bên trái hay bên phải,
| Chẳng ai đáp một lời.
|
| Cắt nữa, rồi cắt nữa,
| Đoạn còn lại ngắn dần,
| Đến chỉ bằng hạt đậu,
| Chim vẫn về bao lần.
:::

## Chỗ canh, và biển khơi

Còn một con đường thứ hai đến định lý này, và nó đi qua âu thứ nhất. Ta gọi một chỗ đậu là *chỗ canh* nếu sau đó không còn lần đậu nào ở xa hơn về bên phải. Có hai trường hợp.

*Có vô hạn chỗ canh.* Ta giữ lại đúng các chỗ ấy. Hôm thứ Tư, đó là các chỗ đậu bên phải: $1$; $0{,}75$; $0{,}667$; $0{,}625$ và tiếp nữa. Sau một chỗ canh không còn chỗ nào xa hơn về bên phải, nên chỗ canh kế tiếp cũng không xa hơn. Các chỗ giữ lại giảm dần.

*Đến lúc nào đó hết chỗ canh, hoặc không có chỗ nào.* Thử lấy một con hải âu mỗi lần đậu xa thêm một chút: $-0{,}5$; $1$; $-1{,}167$; $1{,}25$; $-1{,}3$; $1{,}333$. Nó không có chỗ canh nào, nên ta bắt đầu từ chỗ đậu đầu tiên. Còn danh sách nào có vài chỗ canh thì bắt đầu ngay sau chỗ canh cuối cùng. Từ đấy trở đi không chỗ đậu nào là chỗ canh, nên sau mỗi chỗ đều có một lần đậu xa hơn về bên phải. Ta sang chỗ ấy, rồi từ chỗ ấy lại sang một chỗ xa hơn nữa. Ở đây ta được $-0{,}5$; $1$; $1{,}25$; $1{,}333$ và tiếp nữa. Các chỗ giữ lại tăng dần.

Đằng nào cũng có một dãy con *đơn điệu*. Dãy số nào cũng làm được như thế. Nếu dãy còn bị chặn nữa thì định lý hội tụ đơn điệu ở âu thứ nhất lo nốt phần còn lại.

![Hình 5. Hai danh sách, phía phải vẽ lên trên. Danh sách đầu có vô hạn chỗ canh. Về sau không điểm nào nằm trên đường chấm của một chỗ canh. Danh sách sau không có chỗ canh nào, và lúc nào cũng trèo lên tiếp được.](figs/05-vi.svg)

Không có bức tường thì hỏng cả. Thử lấy một con hải âu bay thẳng ra biển, mỗi hồi chuông xa thêm một mét: $a_n=n$. Gạch bớt dòng kiểu gì thì phần còn lại cũng bay ra biển. Chứng minh tắc ngay ở bước đầu, vì không có tường để chia.

Định lý này dùng vào việc gì? Có người đi tìm chỗ cao nhất trên con đường nối hai ngôi làng. Người ấy cắm một lá cờ, rồi cắm một lá ở chỗ cao hơn, và tiếp tục sao cho độ cao của các lá cờ tiến đến cận trên đúng. Các lá cờ có thể nhảy từ đầu này sang đầu kia con đường. Nhưng con đường thì bị chặn, nên trong đó có một dãy con các lá cờ tiến đến một chỗ. Chương 5 sẽ cho thấy không chỗ nào trên đường cao hơn chỗ ấy. Có thể còn những chỗ khác cao ngang như vậy.

## Con đường đã đi

![Hình 6. Từ một danh sách không chịu dừng đến một chỗ cho cái đĩa.](figs/06-vi.svg)

Rốt cuộc ông Kolumm gắn cái đĩa ngay cạnh cây đèn, chính giữa tường, vì ở đó đinh vít bám chắc nhất. Chỗ ấy tốt nhất cho cái đinh vít và dở nhất cho cái đĩa. Theo quy tắc hôm thứ Tư, con hải âu lần nào cũng đậu cách cây đèn hơn nửa mét.

Trên đường về ông nghĩ đến âu thứ tám. Các vạch phấn ở đó cũng nhảy lên nhảy xuống như con hải âu, nhưng bước nhảy ngày càng ngắn, và ông có cảm giác nước ở đó chỉ có *một* chỗ để về. Chỉ nhìn các vạch phấn mà chưa biết chỗ ấy ở đâu, liệu có biết chắc được điều này không?

## Bí mật toán học

> **Dãy con.** Nếu $n_1<n_2<n_3<\cdots$ là các số tự nhiên thì $a_{n_1},a_{n_2},a_{n_3},\ldots$ là một dãy con của dãy $(a_n)$. Khi đó $n_k\ge k$.
>
> **Cùng giới hạn.** Nếu $a_n\to L$ thì mọi dãy con cũng tiến đến $L$. Vì thế dãy nào có hai dãy con với giới hạn khác nhau thì phân kỳ.
>
> **Bolzano-Weierstrass.** Mọi dãy số thực bị chặn đều có một dãy con hội tụ.
>
> **Dãy con đơn điệu.** Mọi dãy số thực đều có một dãy con đơn điệu.

Ký hiệu $(a_n)$ chỉ cả dãy $a_1,a_2,a_3,\ldots$, còn $a_n\to L$ là cách viết gọn của "hội tụ đến $L$". Dãy không có giới hạn gọi là dãy phân kỳ.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Dãy con | Những dòng bị gạch bằng thước | Chỉ nhìn phần nền nếp |
| Hai chỗ thì không có giới hạn | Đĩa bên trái, đĩa bên phải | Chỉ ra nhanh rằng một dãy phân kỳ |
| Ít nhất một nửa | Hữu hạn cộng hữu hạn vẫn là hữu hạn | Bước không cần quy tắc nào |
| Chia đôi mãi | Đoạn tường nhỏ bằng hạt đậu | Vây một chỗ từ bên ngoài |
| Chỗ canh | Về sau không ai đậu xa hơn về bên phải | Dãy nào cũng có dãy con đơn điệu |
| "Có" và "ở đây này" | Ông Kolumm hỏi nửa nào | Biết một chứng minh cho ta điều gì và không cho điều gì |

## Thử nghĩ xem

1. Đâu là dãy con của $a_1,a_2,a_3,\ldots$? Danh sách một: $a_1,a_4,a_9,a_{16},\ldots$ Danh sách hai: $a_2,a_2,a_3,a_3,\ldots$ Danh sách ba: $a_5,a_4,a_6,a_7,\ldots$
2. Một con hải âu lần lượt đậu ở $1$, $2$, $\frac13$, $4$, $\frac15$, $6$, $\frac17$ và tiếp tục như vậy. Danh sách này không bị chặn. Liệu vẫn có chỗ cho cái đĩa không? Dãy có hội tụ không?
3. Trong danh sách $a_n=\frac1n$, những chỗ đậu nào là chỗ canh? Còn trong danh sách $a_n=n$?

::: {.answers}
**Lời giải.** 1. Chỉ có danh sách một. Danh sách hai dùng mỗi dòng hai lần, danh sách ba đổi thứ tự. 2. Có, ở $0$: các hồi chuông lẻ cho $1,\frac13,\frac15,\frac17$, và dãy này tiến đến $0$. Định lý hứa có một chỗ khi có tường. Không có tường thì vẫn có thể gặp may. Dãy không hội tụ, vì các hồi chuông chẵn cho $2,4,6$ rồi vượt qua mọi số. 3. Với $\frac1n$ thì chỗ nào cũng là chỗ canh, vì mọi chỗ về sau đều nằm xa hơn về bên trái. Với $a_n=n$ thì không có chỗ canh nào, vì chỗ kế tiếp luôn xa hơn về bên phải.
:::

## Ghi chú lịch sử

**Hai người trong một cái tên.** Bernard Bolzano sống ở Praha. Năm 1817 ông in một bài viết để khái niệm giới hạn không còn phải dựa vào hình vẽ. Theo MacTutor, phải đến sau khi ông mất, các ý tưởng của ông mới được nhiều người biết. Theo Encyclopedia of Mathematics, ông đã chứng minh định lý về chỗ của con hải âu, còn Karl Weierstrass về sau tự mình tìm ra định lý ấy. Tên của định lý vì thế ghép hai người không hề làm việc cùng nhau.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Bernard Bolzano", MacTutor. "Bolzano-Weierstrass theorem", Encyclopedia of Mathematics.*

**Sư tử, chó sói và lỗi chương trình.** Năm 1982, Edward Gauss mô tả một cách tìm lỗi trong chương trình máy tính và đặt tên là "hàng rào chó sói". Ông cho biết cách này phát triển từ phương pháp "Sư tử ở Nam Phi" mà ông đã dạy từ thời máy tính còn chạy bằng đèn điện tử. Nói theo câu chuyện của ta thì chương trình là bức tường, lỗi nằm ở đâu đó trên tường, và ta chia đôi. Người lập trình có thể cho chạy một nửa để xem lỗi có ở trong đó không. Ông Kolumm thì khác: ông không có cách nào hỏi bức tường xem là nửa nào.

*Nguồn: E. J. Gauss, "The 'Wolf Fence' algorithm for debugging", Communications of the ACM 25 (1982), tr. 780 (phần tóm tắt).*
