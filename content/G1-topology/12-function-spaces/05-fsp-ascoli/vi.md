---
title: Hai điều luật của ông Ascoli
form: 2
quote: "Cả đời tôi chưa to tiếng với ai. Hỏi gì tôi cũng chỉ đáp chín. Thế mà vẫn vỡ đèn."
by: "Máy số 9, bản tường trình"
---

Chín giờ mười phút, một cỗ máy đâm thủng chiếc đèn trần.

Mỗi năm một lần, ông Ascoli đem một phần thư viện đến hội chợ ở thị trấn bên cạnh, và để làm việc ấy ông đã mượn chiếc vali da ở Chương 5. Sáng nay ông xếp vào đó những cỗ máy hiền nhất mà ông có. Máy số $1$ gặp số nào cũng đáp $1$, máy số $2$ lúc nào cũng đáp $2$, và cứ thế mãi không hết. Nhưng trong chiếc vali này, mỗi máy nằm ở độ cao đúng bằng câu trả lời của mình. Máy số $1$ nằm ngoan, đến máy số $4$ thì nắp không đậy lại được nữa, còn máy số $9$ chính là kẻ đã gặp chiếc đèn.

Thế là không phải cứ đám máy đông vô hạn nào cũng xếp được vào vali. Đám nào thì xếp được?

![Hình 1. Ông Ascoli xếp những cỗ máy lúc nào cũng cho cùng một câu trả lời. Ba máy đầu nằm lọt, từ máy thứ tư trở đi thì thò ra ngoài.](figs/01-vi.svg)

::: {.verse}
**Chiếc vali không chịu đóng**

| Máy hiền chỉ đáp số Ba,
| Máy sau đáp Bốn, máy xa đáp Mười.
| Không rung, không lắc, không cười,
| Ngồi im như sỏi, thảnh thơi cả hàng.
| Chồng lên từng bậc, từng thang,
| Vừa lên máy Chín, đèn vàng còn đâu.
:::

## Khi nào nắp vali đóng được?

Ở Chương 5, một vùng đất là compact nếu mỗi khi có những tấm thảm phủ kín nó thì chỉ cần giữ lại hữu hạn tấm là đủ. Truyện 5.4 cho thấy rằng ở vùng đất có thước đo, điều ấy cũng chính là một điều về những đám đông: **mỗi dãy vô hạn trong vali đều có một phần dồn về một điểm, và điểm ấy cũng nằm trong vali.** Bây giờ mỗi điểm là một cỗ máy. Ta cho số đưa vào chạy từ $0$ đến $1$ và dùng chiếc thước ở truyện 12.2: khoảng cách giữa hai cỗ máy là độ lệch lớn nhất giữa hai đồ thị.

Các máy $1$, $2$, $3$ và những máy tiếp theo hỏng ngay từ đầu. Hai máy bất kỳ cách nhau ít nhất $1$, nên không phần nào của dãy dồn lại được.

Cậu bé Oliver biết cách chữa, vì cậu nhớ Chương 5. Trong mặt phẳng, một tập hợp là compact khi và chỉ khi nó đóng, tức là chứa mọi giới hạn của mình, và bị chặn, tức là nằm gọn trong một cái khung. Vậy phải chặn đám đông lại ở phía trên và phía dưới. Đó là **điều luật 1**, "tại mỗi số đưa vào, hãy ở giữa hai mức chặn": với mỗi số đưa vào có một mức thấp nhất và một mức cao nhất mà câu trả lời của mọi máy trong họ đều không vượt qua. Một họ máy như vậy gọi là **bị chặn từng điểm**.

Số khác thì được phép có mức chặn khác. Hãy lấy các máy "$t$ nhân $x$" trên con đường vô tận, mỗi số $t$ từ $0$ đến $1$ cho một máy. Riêng máy $x$ thì chạy xa mãi, không gì chặn được. Nhưng tại số $7$, mọi câu trả lời của họ này đều nằm giữa $0$ và $7$, tại số $1000$ thì chúng nằm giữa $0$ và $1000$, và điều luật 1 không đòi gì hơn.

## Những con sóng cưa đứt vali

Oliver tin chắc rằng điều luật 1 là đủ, và ông Ascoli để cho cậu xếp thử. Cậu chọn dãy sóng nhân đôi $s_n(x)=\sin(2^n\pi x)$. Không con sóng nào đáp quá $1$ hay dưới $-1$. Cậu đóng nắp rồi ngồi lên trên. Trong giây lát mọi thứ im lặng. Nhưng sóng sau lên xuống nhanh gấp đôi sóng trước, y như lưỡi cưa răng mỗi lúc một mịn. Một dòng bụi da mảnh như sợi chỉ chảy xuống bên hông vali, và những con sóng lần lượt chui ra qua đường cưa.

| Cỗ máy | tại $\frac14$ | tại $\frac18$ | tại $\frac1{16}$ | tại $\frac1{32}$ |
|---|---:|---:|---:|---:|
| $s_1$ | 1 | 0,71 | 0,38 | 0,20 |
| $s_2$ | 0 | 1 | 0,71 | 0,38 |
| $s_3$ | 0 | 0 | 1 | 0,71 |
| $s_4$ | 0 | 0 | 0 | 1 |

Hãy nhìn cột $\frac1{16}$. Ở đó sóng $s_3$ đáp $1$, còn mọi sóng về sau đều đáp $0$. Sóng nào cũng có một số như thế cho riêng mình, đó là $\frac1{2^{n+1}}$. Vậy hai con sóng bất kỳ cách nhau ít nhất $1$. Lần này cũng không phần nào của dãy dồn lại được, dù cả dãy vẫn ở yên trong khung từ $-1$ đến $1$.

Trong một cái khung trên mặt phẳng, ta không thể đặt vô hạn điểm đôi một cách nhau ít nhất $1$. Trong thư viện thì đặt được, vì mỗi con sóng mới lại tìm ra một số đưa vào mới để khác với những con sóng kia.

![Hình 2. Hai cách để không nằm yên trong vali. Bên trái, các câu trả lời chạy đi mất. Bên phải, chúng ở trong khung nhưng thay đổi ngày càng nhanh.](figs/02-vi.svg)

## Một lân cận cho cả họ

Dãy sóng có gì không ổn? Từng con sóng một đều liên tục. Tại số $0$, mọi con sóng đều đáp $0$. Ta cho phép sai số $\frac12$ và hỏi số đưa vào được đi bao xa trước khi câu trả lời chạm đến sai số ấy. Sóng thứ nhất cho đi $\frac1{12}$, sóng thứ hai $\frac1{24}$, sóng thứ ba $\frac1{48}$. Mỗi sóng có một đoạn cho riêng mình, và đoạn sau chỉ dài bằng nửa đoạn trước. Rốt cuộc không còn đoạn nào dùng được cho tất cả.

Giờ hãy so với các máy "$a$ nhân $x$", trong đó $a$ chạy từ $-2$ đến $2$. Khi số đưa vào dịch đi một quãng, câu trả lời dịch nhiều nhất gấp đôi quãng ấy. Vậy với cùng sai số $\frac12$, máy nào cũng an toàn miễn là số đưa vào dịch chưa đến $\frac14$. Một đoạn duy nhất phục vụ được vô hạn cỗ máy.

Đó là **điều luật 2**, "không được thay đổi quá dữ dội": với mỗi số đưa vào $x$ và mỗi sai số cho phép, có một lân cận của $x$ mà trên đó mọi máy trong họ đều giữ được sai số ấy. Một họ như vậy gọi là **đồng liên tục**. Hai chiếu chỉ của nhà vua cũng khác nhau đúng như thế: chiếu thứ nhất cho mỗi giờ một con số chờ riêng, chiếu thứ hai đòi một con số chung cho mọi giờ. Ở đây, cái chung ấy là một lân cận dành cho mọi cỗ máy.

![Hình 3. Cả hai bên đều cho phép sai số 1/2. Bên trái, con sóng sau cần một đoạn ngắn hơn con sóng trước. Bên phải, một đoạn dùng được cho mọi máy từ -2x đến 2x.](figs/03-vi.svg)

Điều luật 2 không cấm những máy dốc. Máy căn bậc hai dựng thẳng đứng ngay từ số $0$, vậy mà vẫn được lên đường, đi một mình hay rủ thêm chín bạn nào cũng xong. Mỗi máy trong nhóm mười máy ấy có một lân cận vừa ý mình, và phần chung của mười lân cận vẫn là một lân cận. Chỉ một họ vô hạn mới phạm được điều luật 2.

| Họ máy, số đưa vào từ 0 đến 1 | Điều luật 1 | Điều luật 2 | Chiếc vali |
|---|---|---|---|
| luôn đáp $n$, với $n=1,2,3,\dots$ | phạm | giữ | thủng đèn |
| các sóng $s_n$ | giữ | phạm | bị cưa |
| $ax$ với $a$ từ $-2$ đến $2$ | giữ | giữ | đóng được |
| chỉ một máy căn bậc hai | giữ | giữ | đóng được |

## Tám mươi mốt đường gấp khúc

Vì sao hai điều luật lại đủ? Ta hãy nhìn một họ thật đông. Một cỗ máy thuộc họ này nếu đáp $0$ khi nhận số $0$, và nếu câu trả lời không bao giờ thay đổi nhiều hơn số đưa vào. Trong họ có những đồ thị thẳng, những đồ thị lượn sóng, và cả những đồ thị có một nghìn góc nhọn.

Cô bé Alice lấy một tờ giấy kẻ ô, mỗi ô có cạnh $\frac14$. Các đồ thị không thể vượt lên trên $1$ hay tụt xuống dưới $-1$, nên tờ giấy có mép trên và mép dưới. Đó là nhờ điều luật 1. Cô vẽ đồ thị của một cỗ máy. Trên mỗi đường kẻ dọc, cô chọn góc ô gần đồ thị nhất. Nếu đồ thị đi qua đúng chính giữa hai góc, cô lấy góc trên. Rồi cô nối các góc ấy bằng những đoạn thẳng. Từ đường kẻ này sang đường kẻ kế tiếp, câu trả lời thay đổi nhiều nhất bằng một cạnh ô. Đó là nhờ điều luật 2. Nếu câu trả lời lên đúng một ô thì góc gần nhất cũng lên đúng một ô. Nếu câu trả lời lên ít hơn thì góc ấy không thể lên nhiều hơn một ô. Lúc đi xuống cũng thế. Vậy góc ô tiếp theo cao hơn một ô, hoặc ngang bằng, hoặc thấp hơn một ô.

![Hình 4. Một cỗ máy trong họ có màu xanh, đường gấp khúc của nó có màu cam. Mỗi khúc đi lên một ô, đi ngang, hoặc đi xuống một ô.](figs/04-vi.svg)

Một đường gấp khúc có bốn khúc, mỗi khúc có ba cách chọn. Tất cả là $3\cdot3\cdot3\cdot3=81$ đường.

Đồ thị cách đường gấp khúc của mình xa nhất là bao nhiêu? Tại các đường kẻ dọc, độ lệch nhiều nhất là nửa ô, vì góc được chọn là góc gần nhất. Ở khúc đi lên, đường gấp khúc lên nhanh ít ra cũng bằng đồ thị, nên độ lệch chỉ đi từ mức ở đường kẻ này đến mức ở đường kẻ kia, và không lúc nào quá nửa ô. Ở khúc đi xuống cũng thế. Ở khúc đi ngang, đồ thị có thể rời ra thêm nửa ô nữa, vì đường kẻ gần hơn chỉ cách nhiều nhất nửa ô. Bởi vậy độ lệch không bao giờ quá một ô, tức là $\frac14$. Họ máy đông vô hạn, vậy mà ai cũng ở sát vách một trong vỏn vẹn $81$ đường.

| Cạnh của ô | Số đường gấp khúc | Máy lệch khỏi đường gấp khúc nhiều nhất |
|---:|---:|---:|
| 1/2 | 9 | 1/2 |
| 1/4 | 81 | 1/4 |
| 1/10 | 59 049 | 1/10 |

Bây giờ lấy một dãy vô hạn bất kỳ gồm các máy trong họ. Chỉ có $81$ đường gấp khúc, nên phải có vô hạn máy của dãy dùng chung một đường. Những máy ấy cách nhau nhiều nhất $\frac14+\frac14=\frac12$. Ta giữ chúng lại và cho các máy khác về nhà. Trong số máy ở lại, lại có vô hạn máy dùng chung một đường trên tờ giấy có cạnh ô $\frac1{10}$, và chúng cách nhau nhiều nhất $\frac15$. Cứ tiếp tục như thế với giấy kẻ ngày càng mịn. Giờ hãy chọn một máy ở đám thứ nhất, rồi ở đám thứ hai chọn một máy đứng sau nó trong dãy, rồi ở đám thứ ba một máy đứng sau nữa, cứ thế mãi. Từ máy thứ hai trở đi, các máy được chọn đều thuộc đám thứ hai nên cách nhau nhiều nhất $\frac15$, từ máy thứ ba trở đi còn gần hơn nữa. Thế là những máy được chọn dồn lại với nhau.

![Hình 5. Giấy kẻ mỗi lúc một mịn hơn. Ở mỗi bước có một đường gấp khúc giữ được vô hạn máy của dãy, và chỉ những máy ấy ở lại.](figs/05-vi.svg)

Ở truyện 12.2, ta đã thấy một dãy máy liên tục dồn lại thì không bao giờ mất đích: có một cỗ máy liên tục mà dãy đi đến. Cỗ máy này cũng đáp $0$ tại $0$, và câu trả lời của nó cũng không bao giờ thay đổi nhiều hơn số đưa vào. Vậy máy này cũng nằm trong họ máy của ta, và nắp vali đóng lại được.

## Trên con đường vô tận

**Định lý Ascoli** nói rằng ở những vùng đất rộng hơn nhiều, hai điều luật vẫn quyết định tất cả. Thứ đưa vào có thể lấy từ một không gian Hausdorff compact địa phương bất kỳ, như ở truyện 12.4, và sự gần nhau được thử bằng những cánh cổng. Ở đó không có giấy kẻ ô. Làm thay việc ấy là định lý Tychonoff từ cung điện ở Chương 9: mỗi thứ đưa vào là một căn phòng, và một cỗ máy chọn trong mỗi phòng một câu trả lời. Khi có điều luật 1, tất cả những cách chọn được phép hợp lại thành một không gian compact. Nhưng đó là nói theo những tờ phiếu của truyện 12.1, vốn chỉ thử từng số một, còn ta thì muốn thử bằng cổng.

Đến đây điều luật 2 giúp ta, và họ máy đông đúc vừa rồi cho thấy giúp ra sao. Hãy đóng cọc tại $0$, $\frac15$, $\frac25$, $\frac35$, $\frac45$ và $1$, rồi lấy hai cỗ máy lệch nhau nhiều nhất $\frac1{10}$ tại sáu cây cọc. Số đưa vào nào cũng có một cây cọc cách nó không quá $\frac1{10}$. Trên đường đi đến cọc, máy thứ nhất thay đổi nhiều nhất $\frac1{10}$. Tại cọc, hai máy lệch nhau nhiều nhất $\frac1{10}$. Trên đường quay về, máy thứ hai thay đổi nhiều nhất $\frac1{10}$. Vậy ở đâu hai máy cũng lệch nhau không quá $\frac3{10}$. **Nếu một họ máy giữ điều luật 2 thì chỉ vài phép thử từng điểm đã canh được trọn một đoạn compact.** Sai số tăng từ $\frac1{10}$ lên $\frac3{10}$, nhưng đóng cọc dày hơn và đòi độ lệch nhỏ hơn thì muốn sai số bé đến đâu cũng được.

![Hình 6. Sáu cây cọc canh cả đoạn. Đi từ số đưa vào đến cọc (1), bước qua chỗ lệch (2), rồi quay về (3).](figs/06-vi.svg)

Hai điều luật cũng không quá khắt khe. Nếu nắp vali đóng được thì cả hai đều phải đúng. Tại một số đưa vào, câu trả lời của một họ compact làm thành một tập số compact, nên bị chặn. Và trong một họ compact, có hữu hạn máy sao cho mọi máy còn lại đều ở gần một trong số đó. Cũng như với mười người bạn lúc nãy, nhóm nhỏ này có chung một lân cận mà trên đó máy nào trong nhóm cũng giữ được sai số cho phép. Máy nào ngoài nhóm cũng ở gần một máy trong nhóm, nên trên lân cận ấy sai số của nó chỉ nhỉnh hơn một chút.

Còn một món nhỏ phải bỏ thêm vào vali. Các máy $\frac xn$ giữ cả hai điều luật, nhưng máy $0$ mà dãy đi đến lại không nằm trong họ máy ấy. Vì thế thứ được đem xếp là **bao đóng**, tức là cả họ cùng với mọi giới hạn của nó.

## Một cốc sữa lạnh

Có một cốc sữa lạnh đặt trong căn phòng ấm. Ta gọi nhiệt độ của phòng là $1$, nhiệt độ của sữa lúc đầu là $0$. Sữa ấm lên với tốc độ đúng bằng phần nhiệt độ còn thiếu. Ta muốn biết nhiệt độ của sữa sau một đơn vị thời gian. Máy tính chia thời gian thành $n$ bước bằng nhau, và trong suốt mỗi bước nó giữ nguyên tốc độ mà sữa có lúc bắt đầu bước ấy.

| Số bước | 1 | 2 | 5 | 10 | 100 |
|---|---:|---:|---:|---:|---:|
| Nhiệt độ vào lúc 1 | 1 | 0,75 | 0,672 | 0,651 | 0,634 |

![Hình 7. Cốc sữa tính bằng 1, 2 và 5 bước, bên dưới là đường cong thật. Đồ thị nào cũng bắt đầu từ 0, và không chỗ nào có độ dốc quá 1.](figs/07-vi.svg)

Mỗi lần tính cho một đồ thị gồm những khúc thẳng. Đồ thị bắt đầu từ $0$, và hệ số góc, hay độ dốc, của các khúc nằm giữa $0$ và $1$. Vậy tất cả những đồ thị này đều nằm trong chiếc vali ta vừa đóng, và một phần nào đó của dãy phải đi đến một đường cong liên tục. Với cốc sữa, ta biết đường cong ấy, và vào lúc $1$ nó có độ cao $0{,}632$. Với nhiều phương trình khác cùng loại thì chẳng ai có công thức. Khi ấy định lý Ascoli vẫn tìm ra một đường cong giới hạn. Muốn biết đường cong ấy thỏa mãn phương trình thì cần thêm một phép tính nữa, mà ở đây ta bỏ qua. Bằng cách này, người ta chứng minh được rằng nghiệm có tồn tại trước khi có ai viết nó ra được.

## Con đường đã đi

![Hình 8. Từ lỗ thủng trên trần đến chiếc nắp đóng lại được.](figs/08-vi.svg)

Đến trưa thì vali đầy. Trong đó có vô hạn cỗ máy, và cả vali chỉ nặng bằng một chiếc ô. Ông Ascoli dán hai điều luật của mình lên nắp. Oliver vừa chạy hết tốc lực dọc hành lang dài và mãi đến chân thang mới dừng lại được. Cậu đọc tấm nhãn, đọc lại lần nữa, rồi đi bộ quay về nhặt chiếc mũ.

::: {.verse}
**Tấm nhãn trên nắp vali**

| Điều đầu: chớ chạy đi xa,
| Hỏi đâu đáp đó, trong nhà mà chơi.
| Điều hai: số nhích chút thôi,
| Cả đàn nhích chút, đừng đòi nhảy cao.
|
| Giữ hai điều ấy thì nào,
| Đông bao nhiêu cũng lọt vào vali.
| Nắp cài một tiếng, ta đi,
| Riêng đàn máy sóng nằm ì ở kho.
:::

Thư viện đã xếp xong vào vali. Ngoài phố có tiếng ai gọi rằng chuyến tàu cuối sẽ chạy tối nay. Người ta mang gì về nhà từ Topolia?

## Bí mật toán học

> **Định nghĩa.** Cho $\mathcal F$ là một họ trong $C(X,\mathbb R^n)$. Họ này **bị chặn từng điểm** nếu với mỗi $x\in X$, tập $\{f(x):f\in\mathcal F\}$ bị chặn. Họ này **đồng liên tục** nếu với mỗi $x\in X$ và mỗi $\varepsilon>0$ có một lân cận $N$ của $x$ sao cho $|f(y)-f(x)|<\varepsilon$ với mọi $f\in\mathcal F$ và mọi $y\in N$.
>
> **Bổ đề.** Trên một họ đồng liên tục, tô pô hội tụ điểm và tô pô compact-mở trùng nhau.
>
> **Định lý (Ascoli).** Cho $X$ là không gian Hausdorff compact địa phương. Bao đóng của $\mathcal F$ trong $C(X,\mathbb R^n)$ với tô pô compact-mở là compact khi và chỉ khi $\mathcal F$ đồng liên tục và bị chặn từng điểm.

Cách đọc các ký hiệu: $\mathcal F$ là họ máy, và mỗi câu trả lời bây giờ là một bộ $n$ số, nên $|\cdot|$ là độ dài trong $\mathbb R^n$. Lân cận $N$ được phép phụ thuộc vào $x$ và $\varepsilon$, nhưng không được phụ thuộc vào $f$.

Chứng minh đi theo các bước của câu chuyện. Theo định lý Tychonoff, bao đóng của $\mathcal F$ đối với những phép thử từng điểm là compact. Bao đóng ấy vẫn đồng liên tục, vì "$|f(y)-f(x)|\le\frac\varepsilon2$" là một điều kiện đóng đối với $f$. Theo bổ đề, nó cũng compact đối với những cánh cổng. Nửa này không cần điều kiện nào về $X$. Nửa kia dùng một vùng compact quanh $x$, và đó là chỗ cần đến tính compact địa phương.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Điều luật 1, bị chặn từng điểm | Cỗ máy đâm thủng đèn trần | Giữ câu trả lời ở mỗi số giữa hai mức chặn |
| Điều luật 2, đồng liên tục | Một đoạn quanh số 0 cho mọi máy từ $-2x$ đến $2x$ | Giữ cho cả họ không thay đổi ngày càng nhanh |
| Bị chặn là chưa đủ | Đường cưa trên vali da | Thấy vì sao cần điều luật 2 |
| Hữu hạn đường gấp khúc | 81 đường trên giấy kẻ ô | Tìm một phần của dãy biết dồn lại |
| Định lý Ascoli | Nắp vali có dán nhãn | Chứng tỏ giới hạn tồn tại, chẳng hạn nghiệm của một phương trình |

## Thử nghĩ xem

1. Chương này bắt đầu từ dãy máy $x$, $x^2$, $x^3$, vân vân, với số đưa vào từ $0$ đến $1$. Chúng phạm điều luật nào, và tại số đưa vào nào?
2. Trong họ máy có các đường gấp khúc, ta đã đòi câu trả lời $0$ tại số $0$. Chiếc vali sẽ ra sao nếu ta bỏ đòi hỏi này và chỉ giữ đòi hỏi kia?
3. Lấy các máy "$x$ cộng $c$" trên con đường vô tận, với $c$ từ $0$ đến $1$. Không máy nào bị chặn cả. Vali có đóng được không, nếu sự gần nhau được thử bằng các cánh cổng?

::: {.answers}
**Lời giải.** 1. Mọi câu trả lời đều nằm giữa $0$ và $1$, nên điều luật 1 được giữ. Điều luật 2 bị phạm tại số $1$. Ở đó máy nào cũng đáp $1$, nhưng tại $0{,}99$, cũng như tại bất kỳ số nào nhỏ hơn $1$, những máy đứng xa trong dãy đáp gần bằng $0$. Vậy không lân cận nào của $1$ dùng được cho tất cả. Tại mỗi số nhỏ hơn $1$ thì điều luật 2 vẫn được giữ. 2. Bây giờ máy nào chỉ biết một câu trả lời cũng được nhận vào, và điều luật 1 bị phạm: máy số $9$ lại đâm vào đèn. Điều luật 2 vẫn được giữ. Nếu đòi câu trả lời tại $0$ phải nằm giữa hai mức, chẳng hạn $0$ và $5$, thì vali lại đóng được. 3. Đóng được. Tại số $x$, các câu trả lời nằm giữa $x$ và $x+1$, và mỗi máy thay đổi đúng bằng số đưa vào. Vậy cả hai điều luật đều đúng. Họ này còn chứa mọi giới hạn của mình, vì $c$ chạy khắp đoạn từ $0$ đến $1$, kể cả hai đầu.
:::

## Ghi chú lịch sử

**Người thủ thư và ông Ascoli thật.** Người thủ thư trong truyện là nhân vật tưởng tượng. Tên ông lấy từ Giulio Ascoli, người đã chứng minh dạng đầu tiên của định lý vào năm 1884. Cesare Arzelà làm cho định lý mạnh lên nhiều. Trong một bài báo năm 1895, ông chỉ ra rằng mỗi dãy hàm giữ cả hai điều luật đều có một phần hội tụ đều. Bài báo có tên "Sulle funzioni di linee", nghĩa là "Về các hàm của đường": ở đó cũng vậy, thứ đưa vào là cả một đường cong. Ở một trường kỹ thuật tại Florence, Arzelà từng dạy một cậu học trò tên là Vito Volterra. Người học trò ấy trở thành một nhà toán học tầm cỡ thế giới và là bạn của ông. Trong ba mươi năm, Arzelà viết cho Volterra $96$ bức thư, và một số thư nói về nghiên cứu của ông về các hàm của đường.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Cesare Arzelà", MacTutor History of Mathematics Archive.*
