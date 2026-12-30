---
title: Ngọn tháp biết trước
form: 2
quote: "Xin đừng giẫm lên các mẫu số."
by: "Tờ giấy dán ở chân thang gác xép"
---

Bức vẽ bắt đầu trên gác xép, men theo cái thang xuống đất, băng qua sân và dừng dưới gốc lê. Đó là một ngọn tháp, vẽ lên mặt sau những tờ hóa đơn mua hạt giống cũ, mỗi tầng một tờ. Cách dựng tháp như vậy Alice học được từ người thợ làm bánh răng. Bữa sáng cô bé bắt đầu với số $\sqrt{61}$, đến trưa thì nhà kho đã hết chỗ.

Cô đang tìm một cặp đầu tiên. Chỉ cần biết một cặp $(x;\ y)$ có $x^2-61y^2=1$, ta nhân lên là được vô số cặp khác. Nhưng chưa ai có cặp nào. Dưới gốc lê họ đã thử một nghìn cạnh mà chẳng cạnh nào dùng được.

Oliver đi dọc theo dải giấy, hết tầng này đến tầng khác. Với cậu, đó là một cách viết quá dài cho một con số xấp xỉ $7{,}8$. Một ngọn tháp thì biết gì về ruộng?

## Ngọn tháp của số bảy

Hai bạn dựng một ngọn nhỏ hơn để xem nó đứng thế nào. Tháp là một con số được viết ra chỉ bằng số nguyên. Lấy $\sqrt7$, khoảng $2{,}646$. Phần nguyên là $2$, đặt vào tầng trệt. Còn lại $\sqrt7-2$, khoảng $0{,}646$. Lật ngược số ấy, tức là lấy một chia cho nó, ta được $1{,}549$. Phần nguyên $1$ đặt vào tầng kế tiếp, phần còn lại lật ngược tiếp, cứ thế mà lên cao mãi. Đó là một **liên phân số**.

Nếu dừng ở một tầng và tính xem đến đó được bao nhiêu, ta có một phân số gần bằng $\sqrt7$. Phân số như thế gọi là **giản phân**. Mấy giản phân đầu tiên là $2$, rồi $2+\tfrac11=3$, rồi $\tfrac52$, rồi $\tfrac83$.

![Hình 1. Ngọn tháp của căn bảy. Mỗi tầng có một số nguyên, bên cạnh là phân số ta có được nếu dừng ở tầng ấy.](figs/01-vi.svg)

Alice không lật ngược các số thập phân, vì lên vài tầng là chúng lấm lem hết. Cô giữ nguyên dấu căn và viết từng số thật chính xác. Chẳng hạn, một chia cho $\sqrt7-2$ là $\frac{\sqrt7+2}3$, vì $(\sqrt7-2)(\sqrt7+2)=7-4=3$. Tiện tay, cô ghi luôn bên cạnh mỗi phân số $x/y$ độ lệch $x^2-7y^2$ của nó.

| Tầng | Số ở tầng ấy | Phần nguyên | Phân số đến đó | Độ lệch |
|---:|---|---:|---:|---:|
| 1 | $\sqrt7$ | 2 | 2/1 | −3 |
| 2 | $(\sqrt7+2)/3$ | 1 | 3/1 | 2 |
| 3 | $(\sqrt7+1)/2$ | 1 | 5/2 | −3 |
| 4 | $(\sqrt7+1)/3$ | 1 | 8/3 | 1 |
| 5 | $(\sqrt7+2)/1$ | 4 | 37/14 | −3 |

Ở tầng $4$ có độ lệch $1$. Cặp số là $(8;\ 3)$, và đó là một đáp số cho bảy thửa ruộng, vì $64=63+1$. Oliver bảo đấy là may mắn thôi, nhiều số thế kia thì thỉnh thoảng cũng phải có một số $1$ chứ.

Nhưng Alice đặt cột độ lệch cạnh cột các số. Bỏ dấu đi, các độ lệch là $3$, $2$, $3$, $1$. Các mẫu số, tính từ tầng ngay phía trên, là $3$, $2$, $3$, $1$.

::: {.verse}
**Ngọn tháp của số bảy**

| Tầng trệt để số hai,
| Ba số một chồng lên.
| Thêm số bốn trên cùng,
| Ngồi thở, tưởng đã yên.
|
| Nhưng phần thừa trên bốn
| Bằng phần thừa trên hai.
| Lại một, một, một nữa,
| Cầu thang cứ thế dài.
:::

## Khoảng hở nằm trong khoảng hở

Bốn con số trùng nhau là lời mời đi tìm lý do, và cũng chỉ là lời mời. Vậy ta hãy hỏi các số ở mỗi tầng đếm cái gì.

Với một cặp $(x;\ y)$, cạnh lớn $x$ đáng lẽ phải bằng $y\sqrt7$, mà không bao giờ bằng. Chỗ chênh nhau giữa hai số ấy ta gọi là khoảng hở. Với $(3;\ 1)$, khoảng hở là $3-\sqrt7$, khoảng $0{,}354$, hơi thừa. Với $(5;\ 2)$, khoảng hở là $2\sqrt7-5$, khoảng $0{,}292$, hơi thiếu. Thừa và thiếu cứ thay phiên nhau, nên ngọn tháp có thể đem khoảng này trừ khoảng kia. Nó lấy khoảng hở mới xếp vào khoảng hở cũ, xếp được bao nhiêu lần thì xếp, và phần còn lại là khoảng hở kế tiếp.

![Hình 2. Khoảng hở của mấy cặp đầu tiên. Số ở mỗi tầng cho biết khoảng hở mới xếp được bao nhiêu lần vào khoảng hở đứng trước.](figs/02-vi.svg)

Vậy số ở tầng $4$ là khoảng hở của $(3;\ 1)$ chia cho khoảng hở của $(5;\ 2)$. Đây là một phân số có căn ở mẫu, và bệnh này có thuốc chữa từ lâu. Ta nhân cả tử và mẫu với hình trong gương của mẫu, tức là chỉ đổi dấu ở giữa:

$$\frac{3-\sqrt7}{2\sqrt7-5}=\frac{(3-\sqrt7)(2\sqrt7+5)}{(2\sqrt7-5)(2\sqrt7+5)}=\frac{\sqrt7+1}{3}$$

Hãy nhìn xuống mẫu. Một số nhân với hình trong gương của nó được $28-25=3$, và đó chính là độ lệch của $(5;\ 2)$, bỏ dấu đi. Không thể khác được. Ở tầng nào thì dưới mẫu cũng là khoảng hở của cặp vừa có, và hình trong gương biến khoảng hở ấy thành độ lệch. **Mẫu của số ở tầng kế tiếp là độ lệch của cặp ta đang có.** Dấu của độ lệch chỉ cho biết ta đang hơi thấp hay hơi cao.

(Còn vì sao tử số lúc nào cũng thành căn cộng một số nguyên, không có hệ số đứng trước căn, thì cuốn cẩm nang đã chứng minh. Ở đây ta tạm tin.)

## Nhà của số một

Giờ ta đã biết độ lệch $1$ trông thế nào khi đứng trong tháp. Đó là một tầng có mẫu bằng $1$, nên số ở tầng ấy là căn cộng một số nguyên. Với số bảy thì đó là $\sqrt7+2$. Bỏ phần nguyên là $4$ đi, còn lại $\sqrt7-2$. Mà đó đúng là phần còn lại ở tầng trệt! Từ đây ngọn tháp lặp lại chính mình, sau tầng $5$ lại là tầng $2$: $1,1,1,4,1,1,1,4$ và cứ thế mãi mãi.

![Hình 3. Bốn mẫu số đi thành vòng. Số 1 đứng đúng chỗ ngọn tháp bắt đầu lại.](figs/03-vi.svg)

Đoạn lặp lại gọi là **chu kỳ**. Chu kỳ của số bảy dài $4$. Thế là số $1$ không đến nhờ may mắn, cũng không nằm ở một chỗ bất kỳ. Lần nào nó cũng đứng ở cuối chu kỳ, và chỉ ở đó thôi.

Và đây là lý do cuộc tìm kiếm có thể dừng. Tháp của một căn bậc hai bao giờ cũng có chu kỳ. Đó là đoạn kết của chương trước, và lý do là chỉ có hữu hạn số có thể đứng ở các tầng, nên phải có một số quay lại. Vì vậy mẫu số $1$ sẽ đến với mọi $d$ không phải số chính phương. Không cần may mắn, cũng không cần cả một mùa hè. **Bao giờ cũng có đáp số.**

Liệu có đáp số nào mà ngọn tháp không cho thấy? Một đáp số $x/y$ nằm cực sát $\sqrt d$. Khoảng cách nhỏ hơn $1$ chia cho $2y^2$. Có một định lý, chứng minh ở Chương 7 của cuốn cẩm nang, nói rằng phân số nào sát đến mức ấy thì phải là một giản phân. Thế nên mọi đáp số đều đứng đâu đó trên cầu thang, và ai leo lần lượt từng tầng thì sẽ đi qua tất cả.

## Số mười ba phải đi hai vòng

Oliver cầm lấy bút chì. Cậu dựng tháp cho số mười ba. Các tầng là $3$ rồi $1,1,1,1,6$, vậy chu kỳ dài $5$. Cậu leo đến cuối chu kỳ, thấy cặp $(18;\ 5)$, và reo lên rằng số mười ba đã xong.

Về độ lớn của độ lệch thì cậu đúng. Bình phương của $18$ là $324$, còn $13\cdot25$ là $325$. Độ lệch là $-1$. Thiếu mất một mét vuông.

Dấu cứ thay phiên nhau, trừ, cộng, trừ, cộng. Đi $4$ tầng như số bảy thì đến nơi gặp dấu cộng. Đi $5$ tầng thì gặp dấu trừ. Nếu độ dài chu kỳ là số lẻ, ta phải đi thêm một vòng nữa. Mười tầng là số chẵn, và ở đó có $(649;\ 180)$, chính cặp số đã chọc thủng mép trên của trang giấy.

![Hình 4. Các độ lệch của số 13. Cuối vòng thứ nhất là −1, cuối vòng thứ hai là 1.](figs/04-vi.svg)

Ai mỏi gối thì có đường tắt. Cặp $(18;\ 5)$ có độ lệch $-1$, nên ta nhân nó với chính nó, và độ lệch thành $1$. Cặp mới là $(324+325;\ 90+90)=(649;\ 180)$. Vẫn là cặp ấy.

## Tầng hai mươi hai

Sau đó thì hai bạn đọc được bức vẽ. Tháp của $\sqrt{61}$ bắt đầu bằng $7$, và chu kỳ là $1,4,3,1,2,2,1,3,4,1,14$. Mười một tầng, một số lẻ. Cuối vòng thứ nhất, ở quãng gần chuồng gà, Alice tìm được $(29\,718;\ 3805)$, với độ lệch $-1$. Còn ở tầng hai mươi hai, dưới gốc lê, là cặp kia:

$$1\,766\,319\,049^2-61\cdot226\,153\,980^2=1$$

![Hình 5. Độ lệch của số 61 trên 22 tầng. Chúng nhảy lên nhảy xuống nhưng không bao giờ lớn, và cuối cùng là số 1.](figs/05-vi.svg)

Đó là đáp số. Nó cũng là đáp số nhỏ nhất, vì không tầng nào bên dưới có số $1$. Thử lần lượt từng cạnh thì chẳng ai tìm ra nổi: mỗi giây một cạnh, suốt ngày đêm, cũng phải bảy năm.

Giờ thì ta hiểu vì sao hàng xóm không giúp được gì.

| $d$ | Chu kỳ | Số tầng phải leo | Đáp số nhỏ nhất |
|---:|---:|---:|---|
| 60 | 4 | 4 | $(31;\ 4)$ |
| 61 | 11 | 22 | $(1\,766\,319\,049;\ 226\,153\,980)$ |
| 62 | 4 | 4 | $(63;\ 8)$ |

Cứ lên một tầng thì phân số lại dài thêm, thường là khoảng nửa chữ số. Chu kỳ ngắn thì đáp số nhỏ, chu kỳ dài thì đáp số khổng lồ. Mà chu kỳ dài hay ngắn thì chẳng liên quan gì đến hàng xóm.

Ba người cháu nhảy múa quanh cây lê. Khi họ đã mệt đứt hơi, bà công chứng viên hỏi thửa ruộng ở đâu.

Bà đã đeo kính lên và tính rồi. Thửa lớn có cạnh $1\,766\,319$ kilômét. Mặt trời rộng chừng $1\,391\,000$ kilômét, nên có thể đặt cả mặt trời lên thửa ruộng ấy mà vẫn còn lối đi vòng quanh. Mỗi thửa nhỏ có cạnh dài hơn nửa đường lên mặt trăng, mà phải có tới sáu mươi mốt thửa. Còn ngọn đồi này, bà nhắc, dài tám trăm mét, và có một con suối chảy qua.

![Hình 6. Thửa ruộng lớn và mặt trời, vẽ cùng một tỉ lệ.](figs/06-vi.svg)

Im lặng một lúc lâu. Người em út ngồi xuống và tháo đôi ủng ra.

## Con đường đã đi

![Hình 7. Từ ngọn tháp đến con số khổng lồ.](figs/07-vi.svg)

Bức vẽ dài quá, không kịp cuộn trước khi trời tối, nên nó cứ nằm nguyên đó. Trên tờ hóa đơn cuối cùng còn thừa một khoảng nhỏ:

::: {.verse}
**Ruộng ở đâu?**

| Mỗi tầng một số treo tường,
| Dưới gạch là độ lệch đường đã qua.
| Khi nào số một hiện ra,
| Hết vòng, tháp lại như là mới xây.
| Vòng nào lẻ, nhớ điều này:
| Leo thêm vòng nữa mới đầy một đôi.
| Bà công chứng hỏi một lời:
| "Ruộng này anh trải ở nơi nào giờ?"
| Đo đi đo lại trên bờ,
| Mặt trời đặt xuống, còn thừa bốn bên.
:::

Alice không nghĩ về độ lớn. Trên tầng hai mươi hai, ngọn tháp vẫn đi tiếp, hết vòng này đến vòng khác, và cứ hai vòng lại có thêm một đáp số. Từ con số khổng lồ kia ta cũng được thêm đáp số, bằng cách nhân nó với chính nó mãi. Đó có phải vẫn là những đáp số ấy không, hay đường này tìm được cặp mà đường kia bỏ sót?

## Bí mật toán học

> **Định lý.** Cho $d$ là số nguyên dương không phải số chính phương. Gọi $k$ là độ dài chu kỳ của liên phân số của $\sqrt d$, và $p_0/q_0,\ p_1/q_1,\ p_2/q_2,\ \ldots$ là các giản phân của nó.
>
> **1.** Mọi nghiệm của $x^2-d\,y^2=\pm1$ với $x,y>0$ đều là một trong các cặp $(p_n;\ q_n)$.
>
> **2.** Các nghiệm là các cặp ở cuối mỗi chu kỳ: $p_{jk-1}^2-d\,q_{jk-1}^2=(-1)^{jk}$ với $j=1,2,3,\ldots$
>
> **3.** Do đó $x^2-d\,y^2=1$ luôn có nghiệm với $y>0$. Nghiệm nhỏ nhất là $(p_{k-1};\ q_{k-1})$ nếu $k$ chẵn, và là $(p_{2k-1};\ q_{2k-1})$ nếu $k$ lẻ.

Cách đọc các ký hiệu: $p_n/q_n$ là phân số ta có ở tầng $n+1$, vì tầng trệt được đánh số $0$. Số $j$ cho biết ta đã leo bao nhiêu vòng. Biểu thức $(-1)^{jk}$ bằng $1$ nếu $jk$ chẵn, bằng $-1$ nếu $jk$ lẻ.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Ngọn tháp của $\sqrt d$ | Cầu thang cứ bắt đầu lại | Lấy lần lượt mọi phân số tốt |
| Khoảng hở | Khoảng này xếp vào khoảng đứng trước | Hiểu các tầng đếm cái gì |
| Mẫu số và độ lệch | Con số dưới gạch, ở tầng trên một bậc | Thấy độ lệch mà không cần bình phương |
| Cuối chu kỳ | Nhà của số 1 | Tìm đáp số nhỏ nhất |
| Chu kỳ lẻ | Đi hai vòng | Từ $-1$ đến $1$ |

## Thử nghĩ xem

1. Tháp của $\sqrt{17}$ có các tầng $4$, rồi $8,8,8$ mãi mãi. Bạn biết ngay điều gì về đáp số cho $17$ thửa ruộng?
2. Vì sao với $d=16$ ngọn tháp chẳng cho ta biết gì?
3. Oliver gặp một tầng có độ lệch $-3$ và muốn dừng ở đó, vì cặp số còn nhỏ. Cậu dùng nó làm được gì, và không làm được gì?

::: {.answers}
**Lời giải.** 1. Chu kỳ dài $1$, là số lẻ. Vì thế ngay tầng trệt đã cho độ lệch $-1$: $4^2-17\cdot1^2=-1$. Tầng thứ hai cho độ lệch $1$, với cặp $(33;\ 8)$, vì $1089=17\cdot64+1$. 2. Căn bằng $4$, một số nguyên. Tháp chỉ có tầng trệt, không còn phần thừa nào, nên không có gì để quay lại. Điều này khớp với việc khi $d$ là số chính phương thì chỉ có nghiệm tầm thường. 3. Cậu có một phân số tốt cho căn, dùng để đo đạc thì được. Nhưng nó không phải đáp số. Nếu cậu nhân cặp ấy với chính nó thì độ lệch là $9$, và muốn có $1$ cậu phải chia cả hai cạnh cho $3$, việc này thường không làm được.
:::

## Ghi chú lịch sử

**Một hai giờ đồng hồ.** Sau lời thách đố của Fermat năm 1657, nhà toán học Pháp Frenicle, người đã lập một bảng dài các đáp số như thế, đố William Brouncker ở Anh giải trường hợp $313$ thửa ruộng. Brouncker tìm ra. Cạnh lớn là $32\,188\,120\,829\,134\,849$, một số có mười bảy chữ số, và ông bảo chỉ mất "một hai giờ". Ông có một phương pháp hoạt động như ngọn tháp. Vì thế ông không phải thử từng cạnh một. Ông chỉ việc leo, mà với số $313$ thì có ba mươi tư tầng.

*Nguồn: MacTutor, "Pell's equation".*

**Từ "lần nào cũng" đến "bao giờ cũng".** Phương pháp của Brouncker cho ra đáp số ở mọi lần có người thử. Còn chuyện với mọi $d$ đều có đáp số thì lại khác, và lúc đầu không ai nêu lý do. Hendrik Lenstra viết rằng khi ấy điều hiển nhiên chỉ có thế này: nếu có nghiệm thì phương pháp sẽ tìm ra. Joseph-Louis Lagrange là người đầu tiên công bố chứng minh rằng bao giờ cũng có nghiệm. Bài in năm 1773, hơn một trăm năm sau Brouncker, và chỗ dựa của nó là việc ngọn tháp quay trở lại.

*Nguồn: H. W. Lenstra, "Solving the Pell equation", MSRI Publications 44, 2008; MacTutor, "Joseph-Louis Lagrange".*
