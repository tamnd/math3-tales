---
title: Chúng xích lại gần nhau
form: 2
quote: "Nĩa vừa hoặc không vừa. Còn vừa với cái gì thì nĩa không chịu trách nhiệm."
by: "Bản hướng dẫn sử dụng, mục 4"
---

Bưu điện mang tới một cái hộp dẹt, bên trong xếp toàn nĩa. Nĩa bằng đồng, cái nào cũng có hai răng, và không cái nào làm ra để ăn. Văn phòng cảng đã chịu thua, không hỏi nước dừng *ở đâu* nữa. Bây giờ họ chỉ muốn biết nước *có dừng hay không*. Họ mua bộ nĩa để làm việc đó, và yêu cầu người giữ âu bắt đầu từ âu thứ tám.

Âu thứ tám vừa cho vào vừa lấy ra. Hồi chuông 1, ông Kolumm cho vào một mét nước, hồi 2 ông tháo ra nửa mét, hồi 3 cho vào một phần ba, hồi 4 tháo ra một phần tư. Nước cứ lên rồi lại xuống.

| Hồi chuông | Việc xảy ra (m) | Độ cao của vạch (m) |
|---:|---|---:|
| 1 | vào 1 | 1,000 |
| 2 | ra 1/2 | 0,500 |
| 3 | vào 1/3 | 0,833 |
| 4 | ra 1/4 | 0,583 |
| 5 | vào 1/5 | 0,783 |
| 10 | ra 1/10 | 0,646 |
| 11 | vào 1/11 | 0,737 |

Các vạch này không theo một chiều nào, nên định lý của âu thứ nhất chẳng giúp được gì. Muốn đánh cược như ở chương trước thì phải nói ra nước sẽ về đâu, mà điều đó không ai biết. Nhưng những cái nĩa không hỏi nước về đâu. Mỗi cái có một độ rộng, chẳng hạn mười xentimét giữa hai răng. Ta áp nĩa vào hai vạch phấn. Nếu cả hai vạch lọt vào giữa hai răng thì nĩa vừa. Cặp vạch cách nhau đúng bằng độ rộng của nĩa thì không lọt.

![Hình 1. Nĩa mười xentimét áp vào hai cặp vạch của âu thứ tám. Cặp vạch về sau thì vừa, cặp vạch lúc đầu thì không.](figs/01-vi.svg)

## Hai vạch bất kỳ trong số các vạch về sau

Vừa một cặp thì chưa nói lên điều gì. Bản hướng dẫn đòi nhiều hơn hẳn. Một người chọn nĩa, hẹp tùy ý. Sau đó ông Kolumm nói ra một hồi chuông. Kể từ hồi ấy, nĩa phải vừa với *hai vạch bất kỳ*, dù hai vạch có liền nhau hay không.

Với nĩa mười xentimét, cô bé Alice chọn hồi chuông 10. Làm sao cô biết được? Cô đi theo dòng nước. Sau hồi 10, nước dâng $\frac1{11}$. Rồi nước rút, nhưng chỉ rút $\frac1{12}$. Rút ít hơn dâng, nên không xuống lại tới vạch 10. Rồi nước dâng $\frac1{13}$, lại ít hơn, nên không lên tới vạch 11. Bước sau đi ngược lại một phần của bước trước, không bao giờ đi ngược lại trọn vẹn. Do đó mọi vạch về sau đều ở giữa vạch 10 và vạch 11, chuông có điểm thêm bao nhiêu hồi cũng vậy. Hai vạch này cách nhau $\frac1{11}$ mét, tức là chừng chín xentimét. Nĩa vừa với mọi cặp.

![Hình 2. Từ hồi chuông 10 trở đi, mọi vạch của âu thứ tám đều nằm giữa vạch 10 và vạch 11.](figs/02-vi.svg)

Với nĩa một xentimét, cô chọn hồi 100, vì $\frac1{101}$ nhỏ hơn một phần trăm. Độ rộng nào cũng làm được. Với nĩa rộng $\varepsilon$, ta lấy một hồi chuông $N$ sao cho $\frac1{N+1}<\varepsilon$.

Dãy số làm được như thế với mọi cái nĩa gọi là **dãy Cauchy**: với mỗi $\varepsilon>0$ có một $N$ sao cho

$$|a_m-a_n|<\varepsilon\qquad\text{với mọi }m,n\ge N.$$

Trong câu này không hề nhắc đến đích. Chỉ có các vạch và khoảng cách giữa chúng.

::: {.verse}
**Lời của cái nĩa**

| Chọn hai vạch về sau,
| Áp tôi vào mà đo.
| Vạch sẽ dừng ở đâu,
| Tôi không hề hỏi dò.
|
| Tôi chỉ xem hai vạch
| Cách nhau rộng hay không.
| Còn đường về bến đỗ,
| Đừng hỏi nĩa bằng đồng.
:::

## Những mẩu vụn của âu thứ chín

Cậu Oliver nghĩ có thể làm nhanh hơn. Vạch nào cũng gần vạch kế tiếp thì chắc là đủ rồi. Cậu sang âu thứ chín để thử.

Ở âu thứ chín ông Kolumm chỉ cho nước vào: một mét, rồi nửa mét, rồi một phần ba, đến hồi chuông $n$ là $\frac1n$. Mỗi hồi chỉ được một mẩu, càng về sau càng như vụn bánh. Sau hồi 100, mỗi bước chưa tới một xentimét. Cái nĩa hẹp vừa với mọi cặp vạch liền nhau, và Oliver đã bắt đầu viết giấy chứng nhận. Lúc ấy Alice lấy cái nĩa *nửa mét* áp vào vạch 10 và vạch 20.

| Từ hồi | Đến hồi | Nước dâng thêm (m) |
|---:|---:|---:|
| 1 | 2 | 0,500 |
| 10 | 20 | 0,669 |
| 20 | 40 | 0,681 |
| 100 | 200 | 0,691 |
| 1000 | 2000 | 0,693 |

Cả bảng không có cặp nào vừa. Ở hàng đầu, nước dâng đúng nửa mét, mà đúng nửa mét là đã không lọt. Những cặp kiểu này thì không thể vừa được. Từ hồi $n$ đến hồi $2n$ có $n$ bước, và bước nhỏ nhất là bước cuối, $\frac1{2n}$. Cộng lại, nước dâng ít nhất

$$n\cdot\frac1{2n}=\frac12.$$

Vì thế không có hồi chuông nào để từ đó cái nĩa này luôn vừa. Các bước tiến đến $0$ mà nước vẫn dâng mãi. Chỉ có điều là rất lâu: sau $12\,367$ hồi chuông, tức là hơn năm trăm ngày, nước mới cao mười mét. Nhưng không có độ cao nào mà nước không vượt qua. Bước nhỏ thì chưa đủ. Nĩa phải vừa với *mọi* cặp, kể cả những cặp ở rất xa nhau.

![Hình 3. Âu thứ chín. Các bước cũng nhỏ dần như ở âu thứ tám, nhưng cứ số hồi chuông gấp đôi thì nước lại cao thêm ít nhất nửa mét.](figs/03-vi.svg)

::: {.verse}
**Âu thứ chín**

| Bước chân nhỏ lại dần dần,
| Đêm qua nước nhích một phân mà thôi.
| Ai nhìn cũng bảo: mệt rồi,
| Chắc mai đứng hẳn, chịu ngồi nghỉ ngơi.
| Cộng từ mười đến hai mươi:
| Vụn gom nửa mét, nước trồi hẳn lên!
| Đếm sang bốn chục, đừng quên:
| Lại hơn nửa mét chồng trên mực này.
:::

## Đích đến từ đâu mà ra

Giờ đến điều văn phòng muốn biết. Ở âu thứ tám, nĩa nào cũng vừa. Từ đó có suy ra được là nước sẽ dừng không?

Chiều ngược lại thì dễ. Nếu các vạch có đích $L$ thì từ một hồi chuông nào đó, vạch nào cũng cách $L$ chưa tới năm xentimét. Muốn đi từ một vạch như thế sang một vạch khác, ta có thể đi qua $L$, và đường ấy ngắn hơn năm cộng năm xentimét. Do đó nĩa mười xentimét vừa. Các vạch cùng đến gần một đích thì cũng gần nhau.

Nhưng biết đâu các vạch xúm lại quanh một kẽ hở? Càng lúc càng sát nhau, mà ở giữa chẳng có số nào? Để trả lời, ta gọi con hải âu của câu chuyện trước.

*Bước một: các vạch không rời khỏi bức tường.* Lấy nĩa một mét. Từ một hồi chuông nào đó, mọi vạch đều cách vạch của hồi ấy chưa tới một mét. Trước hồi ấy chỉ có hữu hạn vạch, trong đó có một vạch cao nhất và một vạch thấp nhất. Vì vậy tất cả các vạch nằm giữa hai độ cao cố định.

*Bước hai: có một chỗ.* Danh sách nào không rời bức tường thì có một chỗ $L$ mà nó quay lại gần hết lần này đến lần khác. Đó là định lý Bolzano-Weierstrass, dùng cho hải âu hay cho vạch phấn đều được.

*Bước ba: mọi vạch đều về đó.* "Hết lần này đến lần khác" thì chưa đủ, ta muốn "từ một hồi nào đó thì luôn luôn". Lấy nĩa năm xentimét, và gọi $N$ là hồi chuông mà từ đó nĩa này vừa với mọi cặp. Sau hồi $N$ có một vạch cách $L$ chưa tới năm xentimét, vì các vạch cứ quay lại gần $L$ mãi. Mọi vạch khác sau hồi $N$ lại cách *vạch ấy* chưa tới năm xentimét. Vì thế chúng cách $L$ chưa tới mười xentimét.

![Hình 4. Một vạch về sau nằm gần L, và mọi vạch về sau khác nằm gần vạch ấy. Vì vậy tất cả đều gần L.](figs/04-vi.svg)

Ở đây năm với năm là mười, còn nói chung thì một nửa $\varepsilon$ với một nửa $\varepsilon$ là $\varepsilon$. Ta được **tiêu chuẩn Cauchy**: một dãy số thực hội tụ khi và chỉ khi nó là dãy Cauchy. Âu thứ tám nhận được giấy chứng nhận. Nước ở đó dừng ở khoảng $0{,}693$ mét. Chỉ cần nhìn hai vạch liền nhau là thấy, vì mọi vạch về sau đều nằm giữa hai vạch ấy: vạch $1000$ ở khoảng $0{,}6926$, vạch $1001$ ở khoảng $0{,}6936$. Nhưng để cấp giấy thì không ai cần biết trước con số này.

## Chưa xong mà đã biết được gì

Bộ nĩa còn làm được một việc nữa. Chúng cho biết một đáp số còn dở dang tốt đến đâu.

Ở âu thứ nhất có tổng $1+\frac14+\frac19+\cdots$, và không ai biết tổng ấy tiến đến đâu. Sau hồi 10, vạch nằm ở khoảng $1{,}5498$. Còn có thể thêm bao nhiêu nữa? Mỗi phần thêm vào đều nhỏ, và nhỏ theo một kiểu cộng lại được:

$$\frac1{11^2}<\frac1{10}-\frac1{11},\qquad\frac1{12^2}<\frac1{11}-\frac1{12},$$

rồi tiếp tục như vậy. Cộng các vế phải lại, $\frac1{11}$ triệt tiêu với $\frac1{11}$, $\frac1{12}$ triệt tiêu với $\frac1{12}$, và còn lại một số nhỏ hơn $\frac1{10}$. Vì vậy từ hồi 10 trở đi nước thêm chưa tới mười xentimét, chuông điểm bao nhiêu hồi cũng thế, và chỗ dừng nằm giữa $1{,}549$ và $1{,}650$. Trong ô thứ mười chín của tờ khai ngày trước, giờ đã có thể ghi một câu khá hơn hai chữ "đâu đó".

## Các vạch trên bức tường toàn phân số

Có một bức tường mà ở đó tiêu chuẩn này không còn đúng. Các cạnh của tấm vải vuông ở âu thứ nhất là $2$, $\frac32$, $\frac{17}{12}$, $\frac{577}{408}$. Đó là những phân số. Chúng giảm dần đến $\sqrt2$ mà không bao giờ xuống thấp hơn, nên hai cạnh bất kỳ về sau đều nằm giữa $\sqrt2$ và cạnh đầu tiên trong số các cạnh về sau. Vì thế cái nĩa nào cũng vừa kể từ một bước nào đó. Nhưng đích của chúng là $\sqrt2$, mà $\sqrt2$ không phải là phân số. Nếu bức tường chỉ biết các phân số thì quả là có một đám xúm lại quanh kẽ hở.

Tranh vẽ bức tường ấy ba lần, mỗi lần lấy một mẩu nhỏ hơn và phóng to hơn. Ở mỗi hàng lại có một cạnh nằm gần $\sqrt2$ hơn nữa. Có những phân số gần $\sqrt2$ bao nhiêu tùy ý, nhưng không phân số nào bằng $\sqrt2$.

![Hình 5. Các cạnh của tấm vải xúm lại gần nhau. Ngay chỗ đáng lẽ là đích thì không có phân số nào.](figs/05-vi.svg)

Trong chứng minh trên, chính chỗ của con hải âu đã giúp ta, và có chỗ ấy là vì trục số không có kẽ hở. Có thể làm ngược lại. Ban đầu chỉ có các phân số. Hễ ở đâu có phân số xúm lại quanh một kẽ hở thì ta đặt vào đó một số mới. Bằng cách ấy có thể dựng nên *toàn bộ* các số thực. Nhiều dãy phân số có thể cho cùng một số. Dãy $1{,}4$; $1{,}41$; $1{,}414$ và tiếp nữa là một dãy như thế, còn các cạnh của tấm vải là một dãy khác. Ta so phân số thứ nhất với cạnh thứ nhất, thứ hai với thứ hai, rồi cứ thế. Hai dãy phân số cho cùng một số mới nếu khoảng cách giữa chúng tiến đến $0$. Ở đây số ấy là $\sqrt2$.

## Con đường đã đi

![Hình 6. Từ cái nĩa không biết đích đến chính cái đích.](figs/06-vi.svg)

Ông Kolumm gửi giấy chứng nhận của âu thứ tám đi, còn bộ nĩa thì giữ lại. Tối đến ông mang nĩa lên âu thứ mười một, nhà ông ở ngay phía trên. Ông thử cái hẹp, thử cái rộng, cuối cùng thử cả cái một mét. Không có hồi chuông nào để từ đó một cái nĩa chịu vừa. Nước ở âu thứ mười một lên xuống mãi, không bao giờ dừng. Với văn phòng thì đến đây là xong hồ sơ. Nhưng ông Kolumm phải ngủ ở đó. Với một chỗ nước không bao giờ yên, chẳng lẽ không nói được điều gì?

## Bí mật toán học

> **Dãy Cauchy.** Với mỗi $\varepsilon>0$ có một $N$ sao cho $|a_m-a_n|<\varepsilon$ với mọi $m,n\ge N$.
>
> **Tiêu chuẩn Cauchy.** Một dãy số thực hội tụ khi và chỉ khi nó là dãy Cauchy.
>
> **Các bước nhỏ đi đủ nhanh.** Nếu $0\le r<1$ và $|a_{n+1}-a_n|\le C\,r^n$ với mọi $n$ thì $(a_n)$ là dãy Cauchy, và giới hạn $L$ của dãy thỏa mãn
> $$|a_n-L|\le\frac{C\,r^n}{1-r}.$$

Phần thứ ba dùng cho những dãy có các bước nhỏ đi theo một tỉ lệ cố định $r$, hoặc nhanh hơn. Số $C$ cho biết bước đầu lớn nhất là bao nhiêu. Lấy ví dụ các bước $\frac12,\frac14,\frac18$ mét và tiếp nữa. Sau bước $\frac18$ còn $\frac1{16},\frac1{32}$ và những bước sau đó. Mỗi bước lấp một nửa chỗ còn thiếu, nên tất cả cộng lại được $\frac18$, bằng hai lần bước kế tiếp.

Với tỉ lệ khác thì cần tổng $1+r+r^2+\cdots+r^k$. Nhân tổng ấy với $1-r$, mọi thứ triệt tiêu, chỉ còn $1-r^{k+1}$, tức là nhiều nhất bằng $1$. Do đó tổng nhiều nhất bằng $\frac1{1-r}$, dù có bao nhiêu bước. Với $r=\frac12$ ta được $2$, với $r=\frac13$ ta được $\frac32$. Ở âu thứ chín, các bước không nhỏ đi theo một tỉ lệ cố định, nên không áp dụng được.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Dãy Cauchy | Cái nĩa vừa với hai vạch bất kỳ về sau | Hỏi có dừng không mà chưa cần biết dừng ở đâu |
| Bước nhỏ thì chưa đủ | Những mẩu vụn của âu thứ chín, từ hồi 10 đến hồi 20 | Nhớ xét cả những cặp ở xa nhau |
| Bị chặn, có một chỗ, tất cả về đó | Bức tường, con hải âu, một nửa với một nửa | Ba bước của chứng minh |
| Sai số khi chưa biết đích | Nước thêm chưa tới mười xentimét | Biết một tổng còn dở dang tốt đến đâu |
| Xúm lại quanh kẽ hở | Tấm vải trên bức tường toàn phân số | Thấy vì sao cần số thực |

## Thử nghĩ xem

1. Muốn chứng minh một dãy *không phải* dãy Cauchy thì phải chỉ ra điều gì?
2. Các vạch là $1,\frac12,\frac13,\frac14$ và tiếp tục như vậy. Từ hồi chuông nào thì nĩa một xentimét vừa với hai vạch bất kỳ?
3. Lúc đầu nước cao $1$ mét. Các bước là $-\frac13,+\frac19,-\frac1{27},+\frac1{81}$ và tiếp nữa, bước sau bằng một phần ba bước trước. Oliver dừng lại sau bước $\frac1{81}$. Cậu còn cách chỗ nước dừng nhiều nhất bao nhiêu?

::: {.answers}
**Lời giải.** 1. Chỉ cần một cái nĩa, tức là một độ rộng mà không hồi chuông nào dùng được: sau hồi nào cũng còn một cặp vạch không vừa. Ở âu thứ chín, đó là nĩa nửa mét với cặp vạch $n$ và $2n$. 2. Từ hồi 100. Mọi vạch về sau nằm giữa $0$ và $\frac1{100}$, và không vạch nào bằng $0$, nên hai vạch bất kỳ cách nhau chưa tới $\frac1{100}$. 3. Bước kế tiếp dài $\frac1{243}$, và mỗi bước sau bằng một phần ba bước trước. Theo phần thứ ba ở trên, tổng $1+\frac13+\frac19+\cdots$ nhiều nhất bằng $\frac32$. Vì thế tất cả các bước còn lại cộng vào nhiều nhất là $\frac1{243}\cdot\frac32=\frac1{162}$. Oliver còn cách chưa tới một phần trăm, mà cậu chưa hề hỏi đích ở đâu.
:::

## Ghi chú lịch sử

**Người đến sớm bốn năm.** Tiêu chuẩn này mang tên Augustin-Louis Cauchy. Nhưng Bernard Bolzano ở Praha đã nêu tiêu chuẩn này trong bài viết năm 1817, bốn năm trước Cauchy. Theo MacTutor, khó có khả năng Cauchy đã đọc Bolzano. Năm 1906, Maurice Fréchet viết về "các điều kiện của Cauchy", còn cụm từ "dãy Cauchy" trong tiếng Anh xuất hiện trên sách báo năm 1920. Tiêu chuẩn mang tên người thứ hai tìm ra. Những cái nĩa chẳng lấy làm phiền.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Bernard Bolzano", MacTutor. J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (C)".*

**Âu thứ tám và âu thứ chín ở Bologna.** Trong một cuốn sách năm 1650, Pietro Mengoli chứng minh rằng tổng $1+\frac12+\frac13+\cdots$ lớn hơn mọi số, dù các số hạng tiến đến $0$. Cũng trong sách ấy có tổng của âu thứ tám, và ông tìm ra giá trị của nó, con số ngày nay ta gọi là logarit tự nhiên của $2$, khoảng $0{,}693$. Tổng của âu thứ nhất thì ông không tìm được. Năm 1735 Leonhard Euler tìm ra: $\frac{\pi^2}6$, khoảng $1{,}6449$. Con số ấy nằm đúng chỗ mà cái nĩa đã chỉ, giữa $1{,}549$ và $1{,}650$.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Pietro Mengoli" và "Leonhard Euler", MacTutor.*
