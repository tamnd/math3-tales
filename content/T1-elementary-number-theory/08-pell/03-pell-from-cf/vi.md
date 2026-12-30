---
title: Ngọn tháp biết trước
form: 2
quote: "Xin đừng giẫm lên các mẫu số."
by: "Tờ giấy dán ở chân thang gác xép"
---

Bức vẽ bắt đầu trên gác xép, men theo cái thang xuống đất, băng qua sân và dừng dưới gốc lê. Đó là một ngọn tháp, vẽ lên mặt sau những tờ hóa đơn mua hạt giống cũ, mỗi tầng một tờ. Cách dựng tháp như vậy Alice học được từ người thợ làm bánh răng. Bữa sáng cô bắt đầu với số $\sqrt{61}$, đến trưa thì nhà kho đã hết chỗ.

Cô đang tìm một cặp đầu tiên. Chỉ cần biết một cặp $(x;\ y)$ có $x^2-61y^2=1$, ta nhân lên là được vô số cặp khác. Nhưng chưa ai có cặp nào. Dưới gốc lê họ đã thử một nghìn cạnh mà chẳng cạnh nào dùng được.

Oliver đi dọc theo dải giấy, hết tầng này đến tầng khác. Với cậu, đó là một cách viết quá dài cho một con số xấp xỉ $7{,}8$. Một ngọn tháp thì biết gì về ruộng?

## Ngọn tháp của số bảy

Hai bạn dựng một ngọn nhỏ hơn để xem nó đứng thế nào. Tháp là một con số được viết ra chỉ bằng số nguyên. Lấy $\sqrt7$, khoảng $2{,}646$. Phần nguyên là $2$, đặt vào tầng trệt. Còn lại $\sqrt7-2$, khoảng $0{,}646$. Lật ngược số ấy, tức là lấy một chia cho nó, ta được $1{,}549$. Phần nguyên $1$ đặt vào tầng kế tiếp, phần còn lại lật ngược tiếp, cứ thế mà lên cao mãi. Đó là một **liên phân số**.

Nếu dừng ở một tầng và tính xem đến đó được bao nhiêu, ta có một phân số gần bằng $\sqrt7$. Phân số như thế gọi là **giản phân**. Hai giản phân đầu tiên là $2$ và $2+\tfrac11=3$, tức là $\tfrac21$ và $\tfrac31$. Muốn có giản phân kế tiếp thì không cần tháo cả ngọn tháp ra. Lấy phân số vừa có, nhân cả tử lẫn mẫu với số ở tầng mới, rồi cộng thêm phân số đứng trước nó, tử với tử, mẫu với mẫu. Tầng $3$ có số $1$, nên ta được $\frac{1\cdot3+2}{1\cdot1+1}=\tfrac52$. Rồi đến $\frac{1\cdot5+3}{1\cdot2+1}=\tfrac83$, và với số $4$ ở tầng $5$ thì được $\frac{4\cdot8+5}{4\cdot3+2}=\tfrac{37}{14}$.

![Hình 1. Ngọn tháp của căn bảy. Mỗi tầng có một số nguyên, bên cạnh là phân số ta có được nếu dừng ở tầng ấy.](figs/01-vi.svg)

Alice giữ nguyên dấu căn và viết từng số thật chính xác. Chẳng hạn, một chia cho $\sqrt7-2$ là $\frac{\sqrt7+2}3$, vì $(\sqrt7-2)(\sqrt7+2)=7-4=3$. Tiện tay, cô ghi luôn bên cạnh mỗi phân số $x/y$ độ lệch $x^2-7y^2$ của nó.

| Tầng | Số ở tầng ấy | Phần nguyên | Phân số đến đó | Độ lệch |
|---:|---|---:|---:|---:|
| 1 | $\sqrt7$ | 2 | 2/1 | −3 |
| 2 | $(\sqrt7+2)/3$ | 1 | 3/1 | 2 |
| 3 | $(\sqrt7+1)/2$ | 1 | 5/2 | −3 |
| 4 | $(\sqrt7+1)/3$ | 1 | 8/3 | 1 |
| 5 | $(\sqrt7+2)/1$ | 4 | 37/14 | −3 |

Ở tầng $4$ có độ lệch $1$. Cặp số là $(8;\ 3)$, và đó là một đáp số cho bảy thửa ruộng, vì $64=63+1$. Oliver bảo đấy chỉ là may mắn.

Nhưng Alice đặt cột độ lệch cạnh cột các số. Bỏ dấu đi, các độ lệch từ tầng $1$ đến tầng $4$ là $3$; $2$; $3$; $1$. Còn các mẫu số, đọc từ tầng $2$ đến tầng $5$, cũng là $3$; $2$; $3$; $1$. Độ lệch ở tầng nào thì bằng mẫu số ở tầng ngay trên.

::: {.verse}
**Ngọn tháp của số bảy**

| Tầng trệt để số hai,
| Ba con một chồng lên.
| Thêm số bốn trên cùng,
| Ngồi thở, tưởng đã yên.
|
| Nhưng phần thừa trên bốn
| Bằng phần thừa trên hai.
| Lại một, một, một nữa,
| Cầu thang cứ thế dài.
:::

## Khoảng hở nằm trong khoảng hở

Bốn con số trùng nhau thì đáng để ta đi tìm lý do, chứ chưa phải là lý do. Vậy ta hãy hỏi các số ở mỗi tầng đếm cái gì.

Với một cặp $(x;\ y)$, cạnh lớn $x$ đáng lẽ phải bằng $y\sqrt7$, mà không bao giờ bằng. Chỗ chênh nhau giữa hai số ấy ta gọi là khoảng hở. Với $(3;\ 1)$, khoảng hở là $3-\sqrt7$, vào cỡ $0{,}3542$, hơi thừa. Với $(5;\ 2)$, khoảng hở là $2\sqrt7-5$, vào cỡ $0{,}2915$, hơi thiếu. Cặp kế tiếp làm theo quy tắc lúc nãy: một lần $(5;\ 2)$, cộng thêm $(3;\ 1)$, được $(8;\ 3)$. Bên thừa gặp bên thiếu nên hai khoảng hở trừ nhau: $0{,}3542-0{,}2915=0{,}0627$, và đó là khoảng hở của $(8;\ 3)$. Tầng nào cũng vậy. Lấy khoảng hở mới xếp vào khoảng hở cũ, xếp được bao nhiêu lần thì xếp, và phần còn lại là khoảng hở kế tiếp.

![Hình 2. Khoảng hở của mấy cặp đầu tiên. Số ở mỗi tầng cho biết khoảng hở mới xếp được bao nhiêu lần vào khoảng hở đứng trước: 1,82 lần ở tầng 3, 1,22 lần ở tầng 4 và 4,65 lần ở tầng 5.](figs/02-vi.svg)

Vậy số ở tầng $4$ là khoảng hở của $(3;\ 1)$ chia cho khoảng hở của $(5;\ 2)$. Phân số này có căn ở mẫu. Ta nhân cả tử và mẫu với hình trong gương của mẫu, tức là chỉ đổi dấu ở giữa:

$$\frac{3-\sqrt7}{2\sqrt7-5}=\frac{(3-\sqrt7)(2\sqrt7+5)}{(2\sqrt7-5)(2\sqrt7+5)}=\frac{\sqrt7+1}{3}$$

Hãy nhìn xuống mẫu. Một số nhân với hình trong gương của nó được $28-25=3$, và đó chính là độ lệch của $(5;\ 2)$, bỏ dấu đi. Ở tầng nào thì dưới mẫu cũng là khoảng hở của cặp vừa có, và hình trong gương biến khoảng hở ấy thành độ lệch. **Mẫu của số ở tầng kế tiếp là độ lệch của cặp ta đang có.** Dấu của độ lệch chỉ cho biết ta đang hơi thấp hay hơi cao.

(Còn vì sao tử số lúc nào cũng thành căn cộng một số nguyên, không có hệ số đứng trước căn, thì cuốn cẩm nang đã chứng minh. Ở đây ta tạm tin.)

## Nhà của số một

Giờ ta đã biết độ lệch $1$ trông thế nào khi đứng trong tháp. Đó là một tầng có mẫu bằng $1$, nên số ở tầng ấy là căn cộng một số nguyên. Với số bảy thì đó là $\sqrt7+2$. Bỏ phần nguyên là $4$ đi, còn lại $\sqrt7-2$. Mà đó đúng là phần còn lại ở tầng trệt! Từ đây ngọn tháp lặp lại chính mình, sau tầng $5$ lại là tầng $2$: $1$; $1$; $1$; $4$; $1$; $1$; $1$; $4$ và cứ thế mãi mãi.

![Hình 3. Bốn mẫu số đi thành vòng. Số 1 đứng đúng chỗ ngọn tháp bắt đầu lại.](figs/03-vi.svg)

Đoạn lặp lại gọi là **chu kỳ**. Chu kỳ của số bảy dài $4$, gồm bốn tầng từ tầng $2$ đến tầng $5$. Mẫu số $1$ đứng ở tầng cuối của chu kỳ, tức là tầng $5$, và chỉ ở đó thôi. Cặp số có độ lệch ấy thì đứng thấp hơn một tầng, ở tầng $4$. Nói chung, nếu chu kỳ dài $k$ thì cặp đầu tiên có độ lệch $1$ hoặc $-1$ đứng ở tầng $k$.

Có phải hễ $d$ không phải số chính phương là số $1$ ấy sẽ đến? Chỉ có hữu hạn số có thể đứng ở các tầng, nên phải có một số quay lại. Chương trước đã cho thấy điều này, với khách thì đông mà ghế thì ít. Nhưng biết đâu số quay lại là một số ở lưng chừng tháp. Ở đây ta cần thêm một điều nữa: số ở một tầng cũng quyết định luôn số ở tầng ngay dưới. Chương 7 của cuốn cẩm nang chứng minh điều này, còn ta tạm tin. Vậy nếu hai tầng có cùng một số thì hai tầng ngay dưới chúng cũng có cùng một số, cứ thế xuống tới tầng $2$. Cho nên số ở tầng $2$ phải quay lại. Mà số ấy có được là nhờ lật ngược phần còn lại ở tầng trệt, tức là $\sqrt d$ bỏ đi phần nguyên. Vậy trên cao có một tầng cũng còn lại đúng phần ấy, và số ở tầng đó là căn cộng một số nguyên. Mẫu của nó bằng $1$. **Bao giờ cũng có đáp số.**

Liệu có đáp số nào mà ngọn tháp không cho thấy? Một đáp số $x/y$ nằm cực sát $\sqrt d$. Khoảng cách nhỏ hơn $1$ chia cho $2y^2$. Có một định lý, chứng minh ở cùng chương ấy, nói rằng phân số nào sát đến mức ấy thì phải là một giản phân. Thế nên mỗi đáp số đều đứng ở một tầng nào đó, và ai leo lần lượt từng tầng thì sẽ gặp tất cả.

## Số mười ba phải đi hai vòng

Oliver cầm lấy bút chì. Cậu dựng tháp cho số mười ba. Các tầng là $3$ rồi $1$; $1$; $1$; $1$; $6$, vậy chu kỳ dài $5$. Cậu leo đến tầng $5$, thấy cặp $(18;\ 5)$, và reo lên rằng số mười ba đã xong.

Bỏ dấu đi thì cậu đúng. Bình phương của $18$ là $324$, còn $13\cdot25$ là $325$. Độ lệch là $-1$. Thiếu mất một mét vuông.

Dấu cứ thay phiên nhau, trừ, cộng, trừ, cộng. Ở tầng $4$, như với số bảy, là dấu cộng, còn ở tầng $5$ là dấu trừ. Nếu độ dài chu kỳ là số lẻ, ta phải đi thêm một vòng nữa. Mười là số chẵn, và ở tầng $10$ có $(649;\ 180)$, chính cặp số đã chọc thủng mép trên của trang giấy.

![Hình 4. Các độ lệch của số 13. Ở tầng 5 là −1, và ở tầng 10, sau một vòng nữa, là 1.](figs/04-vi.svg)

Ai mỏi gối thì có đường tắt. Cặp $(18;\ 5)$ có độ lệch $-1$, nên ta nhân nó với chính nó, và độ lệch thành $1$. Cặp mới là $(324+325;\ 90+90)=(649;\ 180)$.

## Tầng hai mươi hai

Sau đó thì hai bạn đọc được bức vẽ. Tháp của $\sqrt{61}$ bắt đầu bằng $7$, và chu kỳ là $1$; $4$; $3$; $1$; $2$; $2$; $1$; $3$; $4$; $1$; $14$. Mười một tầng, một số lẻ. Ở tầng $11$, quãng gần chuồng gà, Alice tìm được $(29\,718;\ 3805)$, cặp số cô từng gặp trên một tấm bản đồ cũ, với độ lệch $-1$. Còn ở tầng hai mươi hai, dưới gốc lê, là cặp kia:

$$1\,766\,319\,049^2-61\cdot226\,153\,980^2=1$$

![Hình 5. Độ lệch của số 61 trên 22 tầng. Chúng nhảy lên nhảy xuống nhưng không bao giờ lớn, và cuối cùng là số 1.](figs/05-vi.svg)

Đó cũng là đáp số nhỏ nhất, vì không tầng nào bên dưới có số $1$. Thử lần lượt từng cạnh thì chẳng ai tìm ra nổi: mỗi giây một cạnh, suốt ngày đêm, cũng phải bảy năm.

Giờ thì ta hiểu vì sao hàng xóm không giúp được gì.

| $d$ | Chu kỳ | Số tầng phải leo | Đáp số nhỏ nhất |
|---:|---:|---:|---|
| 60 | 4 | 4 | $(31;\ 4)$ |
| 61 | 11 | 22 | $(1\,766\,319\,049;\ 226\,153\,980)$ |
| 62 | 4 | 4 | $(63;\ 8)$ |

Cứ lên một tầng thì phân số lại dài thêm, thường là khoảng nửa chữ số. Vì thế chu kỳ ngắn thì đáp số thường nhỏ, chu kỳ dài thì đáp số thường khổng lồ. Mà hai số đứng cạnh nhau có thể có chu kỳ dài ngắn rất khác nhau.

Ba người cháu nhảy múa quanh cây lê. Khi họ đã mệt đứt hơi, bà công chứng viên hỏi thửa ruộng ở đâu.

Bà đã đeo kính lên và tính rồi. Thửa lớn có cạnh $1\,766\,319$ km. Mặt trời rộng chừng $1\,391\,000$ km, nên có thể đặt cả mặt trời lên thửa ruộng ấy mà vẫn còn lối đi vòng quanh. Mỗi thửa nhỏ có cạnh dài hơn nửa đường lên mặt trăng, mà phải có tới sáu mươi mốt thửa. Còn ngọn đồi này, bà nhắc, dài tám trăm mét, và có một con suối chảy qua.

![Hình 6. Thửa ruộng lớn và mặt trời, vẽ cùng một tỉ lệ.](figs/06-vi.svg)

Im lặng một lúc lâu. Người em út ngồi xuống và tháo đôi ủng ra.

## Con đường đã đi

![Hình 7. Từ ngọn tháp đến con số khổng lồ.](figs/07-vi.svg)

Bức vẽ dài quá, không kịp cuộn trước khi trời tối, nên nó cứ nằm nguyên đó. Trên tờ hóa đơn cuối cùng còn thừa một khoảng nhỏ:

::: {.verse}
**Ruộng ở đâu?**

| Mỗi tầng một số treo tường,
| Mẫu kia ghi độ lệch đường đã qua.
| Khi nào số một hiện ra,
| Hết vòng, tháp lại như là mới xây.
| Vòng nào lẻ, nhớ điều này:
| Leo thêm vòng nữa mới đầy một đôi.
| Chẳng vuông thì cứ leo thôi,
| Thế nào đáp số cũng ngồi trên cao.
| Bà công chứng hỏi: "Thế sao,
| Ruộng kia trải xuống chỗ nào cho xong?"
| Đo đi đo lại trên đồng,
| Mặt trời đặt xuống mà không kín bờ.
:::

Alice không nghĩ về độ lớn. Trên tầng hai mươi hai, ngọn tháp vẫn đi tiếp, hết vòng này đến vòng khác, và cứ hai mươi hai tầng lại có thêm một đáp số. Từ con số khổng lồ kia ta cũng được thêm đáp số, bằng cách nhân nó với chính nó mãi. Đó có phải vẫn là những đáp số ấy không, hay đường này tìm được cặp mà đường kia bỏ sót?

## Bí mật toán học

> **Định lý.** Cho $d$ là số nguyên dương không phải số chính phương. Gọi $k$ là độ dài chu kỳ của liên phân số của $\sqrt d$, và $p_0/q_0,\ p_1/q_1,\ p_2/q_2,\ \ldots$ là các giản phân của nó.
>
> **1.** Mọi nghiệm của $x^2-d\,y^2=\pm1$ với $x,y>0$ đều là một trong các cặp $(p_n;\ q_n)$.
>
> **2.** Các nghiệm là các cặp ở các tầng $k$, $2k$, $3k$, và cứ thế: $p_{jk-1}^2-d\,q_{jk-1}^2=(-1)^{jk}$ với $j=1,2,3,\ldots$
>
> **3.** Do đó $x^2-d\,y^2=1$ luôn có nghiệm với $y>0$. Nghiệm nhỏ nhất là $(p_{k-1};\ q_{k-1})$ nếu $k$ chẵn, và là $(p_{2k-1};\ q_{2k-1})$ nếu $k$ lẻ.

Cách đọc các ký hiệu: $p_n/q_n$ là phân số ta có ở tầng $n+1$, vì các giản phân được đánh số từ $0$. Số $j$ cho biết ta đã leo bao nhiêu vòng. Biểu thức $(-1)^{jk}$ bằng $1$ nếu $jk$ chẵn, bằng $-1$ nếu $jk$ lẻ.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Ngọn tháp của $\sqrt d$ | Cầu thang cứ bắt đầu lại | Lấy lần lượt mọi phân số tốt |
| Khoảng hở | Khoảng này xếp vào khoảng đứng trước | Hiểu các tầng đếm cái gì |
| Mẫu số và độ lệch | Con số dưới gạch, ở tầng trên một bậc | Thấy độ lệch mà không cần bình phương |
| Cuối chu kỳ | Tầng có mẫu số bằng 1 | Tìm đáp số nhỏ nhất |
| Chu kỳ lẻ | Đi hai vòng | Từ $-1$ đến $1$ |

## Thử nghĩ xem

1. Tháp của $\sqrt{17}$ có các tầng $4$, rồi $8$; $8$; $8$ mãi mãi. Bạn biết ngay điều gì về đáp số cho $17$ thửa ruộng?
2. Vì sao với $d=16$ ngọn tháp chẳng cho ta biết gì?
3. Oliver gặp một tầng có độ lệch $-3$ và muốn dừng ở đó, vì cặp số còn nhỏ. Cậu dùng nó làm được gì, và không làm được gì?

::: {.answers}
**Lời giải.** 1. Chu kỳ dài $1$, là số lẻ. Vì thế ngay tầng trệt đã cho độ lệch $-1$: $4^2-17\cdot1^2=-1$. Tầng thứ hai cho độ lệch $1$, với cặp $(33;\ 8)$, vì $1089=17\cdot64+1$. 2. Căn bằng $4$, một số nguyên. Tháp chỉ có tầng trệt, không còn phần thừa nào, nên không có gì để quay lại. Điều này khớp với việc khi $d$ là số chính phương thì chỉ có nghiệm tầm thường. 3. Cậu có một phân số tốt cho căn, dùng để đo đạc thì được. Nhưng nó không phải đáp số. Nếu cậu nhân cặp ấy với chính nó thì độ lệch là $9$, và muốn có $1$ cậu phải chia cả hai cạnh cho $3$, việc này thường không làm được.
:::

## Ghi chú lịch sử

**Một hai giờ đồng hồ.** Sau lời thách đố của Fermat năm 1657, nhà toán học Pháp Frenicle, người đã lập một bảng dài các đáp số như thế, đố William Brouncker ở Anh giải trường hợp $313$ thửa ruộng. Brouncker tìm ra. Cạnh lớn là $32\,188\,120\,829\,134\,849$, một số có mười bảy chữ số, và ông bảo chỉ mất "một hai giờ". Ông có một phương pháp hoạt động như ngọn tháp, nên không phải thử từng cạnh một. Với số $313$ thì có ba mươi tư tầng.

*Nguồn: MacTutor, "Pell's equation".*

**Từ "lần nào cũng" đến "bao giờ cũng".** Phương pháp của Brouncker cho ra đáp số ở mọi lần có người thử. Còn chuyện với mọi $d$ đều có đáp số thì lại khác, và lúc đầu không ai nêu lý do. Hendrik Lenstra viết rằng khi ấy điều hiển nhiên chỉ có thế này: nếu có nghiệm thì phương pháp sẽ tìm ra. Joseph-Louis Lagrange là người đầu tiên công bố chứng minh rằng bao giờ cũng có nghiệm. Bài in năm 1773, hơn một trăm năm sau Brouncker, và chỗ dựa của nó là việc ngọn tháp quay trở lại.

*Nguồn: H. W. Lenstra, "Solving the Pell equation", MSRI Publications 44, 2008; MacTutor, "Joseph-Louis Lagrange".*
