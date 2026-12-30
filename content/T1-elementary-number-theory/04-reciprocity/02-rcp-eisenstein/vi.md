---
title: Bà gác chuông và nửa vòng lấm bùn
form: 2
quote: "Quả chuông ấy từ bé đến giờ chưa nhìn thấy ai, nên với ai nó cũng quý."
by: "Bà Quennadom, nói về quả chuông trong sương"
---

Trên đồi của bà Quennadom, sương dày đến nỗi khách tới chơi chỉ biết tin là mình vẫn còn đôi giày dưới chân. Vì thế mới có quả chuông. Mặt đồng hồ của bà là một con đường tròn lát mười một phiến đá, đánh số từ $0$ đến $10$, và ngay trên phiến $0$ có thả một sợi dây. Ai đi vòng tới phiến ấy hoặc đi qua nó đều chạm vào dây, và chuông kêu một tiếng. Nhờ vậy bà Quennadom cứ ngồi trong bếp giữa đống mộc qua mà biết người ta đã đi mấy vòng, dù không biết đó là ai, cũng không biết người ấy sẽ dừng ở đâu.

Nửa xa của con đường, từ phiến $6$ đến phiến $10$, nằm trong đầm lầy. Ai dừng ở các phiến $1$ đến $5$ thì về với đôi giày sạch, còn ai dừng ở $6$ đến $10$ thì không.

Alice và Oliver băng qua thung lũng, mang theo câu hỏi hôm qua: trên mặt đồng hồ có thứ gì đếm được, mà đếm xong là biết một số có phải số chính phương ở đó không, chẳng cần đi tìm căn của nó? Bà Quennadom bảo xưa nay bà vẫn làm thế chứ có bao giờ làm khác. Muốn hỏi về số $7$, bà cho người đi năm chuyến, mỗi bước dài bảy phiến đá, rồi ngồi đếm tiếng chuông. Cô bé Alice được phát một cái bàn chải và đứng ở cửa. Cô lại đếm một thứ khác.

![Hình 1. Con đường mười một phiến đá. Chuông treo trên phiến 0, nửa xa nằm trong đầm lầy.](figs/01-vi.svg)

Một quả chuông với một cái bàn chải thì biết gì về số chính phương?

## Năm chuyến đi trong sương

Oliver đi. Chuyến thứ nhất một bước dài bảy phiến, chuyến thứ hai hai bước, cứ thế cho đến năm bước, chuyến nào cũng bắt đầu lại từ $0$. Năm là một nửa của mười phiến đá không có dây chuông. Chẳng hạn, chuyến thứ ba dài $21$ phiến. Nó đi qua dây chuông một lần, hết mười một phiến, còn lại mười. Vậy nó dừng ở $10$, giữa đầm lầy.

| Chuyến | Chiều dài | Số tiếng chuông | Dừng ở | Giày |
|:---:|:---:|:---:|:---:|:---|
| 1 | 7 | 0 | 7 | lấm bùn |
| 2 | 14 | 1 | 3 | sạch |
| 3 | 21 | 1 | 10 | lấm bùn |
| 4 | 28 | 2 | 6 | lấm bùn |
| 5 | 35 | 3 | 2 | sạch |

Trong bếp, chuông đã kêu bảy tiếng. Ngoài cửa, có ba lần giày lấm bùn. "Bảy," bà Quennadom nói. "Ba ạ," Alice nói. Hai người nhìn nhau như nhìn một người không biết đếm.

::: {.verse}
**Đi trong sương**

| Sương dày che khuất bàn chân,
| Bước dài bảy phiến, lại gần dây chuông.
| Boong! Nghe một tiếng trong sương:
| Là chân đã hết con đường tròn xoay.
| Giày ai lấm bẩn thế này?
| Là vừa dừng ở đầm lầy đó thôi.
| Ba đôi, bảy tiếng, lạ đời:
| Sao mà cùng lẻ? Hỏi người hay chuông?
:::

## Bùn biết điều gì

Ta bắt đầu từ bùn, vì ở đó có người quen cũ. Một phiến đá trong đầm lầy có thể gọi bằng hai cách. Phiến $7$ đứng sau dây chuông bảy phiến, hay là đứng trước dây chuông bốn phiến, nên có thể viết nó là $-4$. Viết như thế thì năm chuyến đi dừng ở

$$-4,\quad3,\quad-1,\quad-5,\quad2.$$

Bỏ dấu đi thì còn các số $4,3,1,5,2$. Ta gọi đó là những **đường về**, vì đó là đoạn ngắn nhất để trở lại chỗ dây chuông. Mỗi số từ $1$ đến $5$ xuất hiện đúng một lần.

![Hình 2. Các đường về là những số từ 1 đến 5 xếp theo thứ tự khác. Mũi tên màu cam là của các chuyến lấm bùn.](figs/02-vi.svg)

Đó không phải là may mắn. Giả sử hai chuyến $k$ và $l$ có đường về dài bằng nhau, chẳng hạn bằng $3$. Nếu cả hai cùng dừng ở $3$ thì hiệu hai chiều dài là một số vòng trọn vẹn. Nếu một chuyến dừng ở $3$, chuyến kia dừng ở $-3$, thì tổng hai chiều dài là một số vòng trọn vẹn. Vậy $11$ phải là ước của $7\cdot(k-l)$ hoặc của $7\cdot(k+l)$. Nhưng $11$ là số nguyên tố và không phải ước của $7$, còn $k-l$ và $k+l$ thì nhỏ hơn $11$ và khác $0$.

Bây giờ nhân cả năm chuyến với nhau. Trên mặt đồng hồ, ta có thể nhân các chiều dài, hoặc nhân các phiến đá mà những chuyến ấy dừng lại. Hai tích dừng ở cùng một phiến.

- Nhân các chiều dài: $7\cdot14\cdot21\cdot28\cdot35$, tức là $7^5$ nhân với $1\cdot2\cdot3\cdot4\cdot5$.
- Nhân các phiến đá: $(-4)\cdot3\cdot(-1)\cdot(-5)\cdot2$. Đó lại là các số từ $1$ đến $5$, kèm ba dấu trừ, tức là $-1$ nhân với $1\cdot2\cdot3\cdot4\cdot5$.

Có được giản ước tích $1\cdot2\cdot3\cdot4\cdot5=120$ không? Lấy số thứ nhất trừ số thứ hai thì được $(7^5+1)\cdot120$. Đó là một số vòng trọn vẹn, nên $11$ là ước của nó. Nhưng $11$ là số nguyên tố và không phải ước của số nào từ $1$ đến $5$. Vậy $11$ phải là ước của $7^5+1$, nghĩa là $7^5$ dừng ở $-1$. Ta đi thử cũng thấy thế. $7^2=49$ dừng ở $5$. $7^4$ dừng cùng chỗ với $5\cdot5=25$, tức là ở $3$. Còn $7^5$ dừng cùng chỗ với $3\cdot7=21$, tức là ở $10$, ngay trước dây chuông một phiến.

Đó chính là câu trả lời, nhờ phép thử của Euler ở chương trước. Trên mặt mười một vạch, phép thử ấy xem lũy thừa bậc năm của một số. Số $3$ là số chính phương ở đó, và $3^5=243=22\cdot11+1$ dừng ở $1$. Số $2$ thì không phải, và $2^5=32=3\cdot11-1$ dừng ở $-1$. Nói chung, $a^{\frac{p-1}2}$ dừng ở $1$ nếu $a$ là số chính phương trên mặt $p$ vạch, và dừng ở $-1$ nếu không phải. Mỗi chuyến lấm bùn góp một dấu trừ. Vậy số chuyến lấm bùn chẵn thì $a$ là số chính phương, lẻ thì không. Đó là bổ đề Gauss. Có ba lần giày lấm bùn, nên $7$ không phải số chính phương trên mặt mười một vạch.

## Chuông biết điều gì

Còn chuông thì sao? Chuông kêu bảy tiếng, và Oliver nghĩ chắc có một người đếm nhầm. Thế là cậu đi lại, với những bước dài khác.

| Mỗi bước dài | Tiếng chuông | Chuyến lấm bùn | Có là số chính phương trên mặt 11 vạch? |
|:---:|:---:|:---:|:---|
| 3 | 2 | 2 | có, $5\cdot5=3+2\cdot11$ |
| 5 | 4 | 2 | có, $4\cdot4=5+11$ |
| 7 | 7 | 3 | không |
| 9 | 10 | 2 | có, $3\cdot3$ |

Hai số đếm được không nhất thiết bằng nhau, nhưng ở hàng nào chúng cũng cùng chẵn hoặc cùng lẻ. Một quả chuông chưa nhìn thấy chiếc giày nào thì cớ gì lại ăn khớp với bùn như vậy?

Alice mặc kệ các số lớn nhỏ ra sao, và chỉ hỏi từng số là chẵn hay lẻ. Hãy xem chuyến thứ ba. Nó dài $21=11\cdot1+10$, tức là một vòng và mười phiến đá.

- Chiều dài $21=7\cdot3$ cùng chẵn lẻ với số thứ tự của chuyến, ở đây là $3$, vì bước dài $7$ là số lẻ.
- Phần đi trọn vòng, $11\cdot1$, cùng chẵn lẻ với số tiếng chuông, ở đây là $1$, vì số vạch của mặt đồng hồ là số lẻ.
- Nếu giày sạch thì chỗ dừng cũng chính là đường về. Nếu giày lấm bùn thì đường về bằng $11$ trừ đi chỗ dừng, ở đây là $11-10=1$. Vì $11$ là số lẻ, lấy $11$ trừ đi một số chẵn thì được số lẻ, trừ đi một số lẻ thì được số chẵn. Vậy mỗi chuyến lấm bùn làm đổi chẵn lẻ một lần.

Gộp lại, với mỗi chuyến, số thứ tự cùng chẵn lẻ với tổng **tiếng chuông + đường về + 1 nếu giày lấm bùn**.

![Hình 3. Năm chuyến đi nhìn theo chẵn lẻ. Ở mỗi hàng, ô đầu và ô cuối cùng màu, tuy không cùng số.](figs/03-vi.svg)

Giờ thì cộng các hàng lại. Bên trái là các số thứ tự, $1+2+3+4+5=15$. Bên phải là tất cả tiếng chuông, tất cả chuyến lấm bùn và tất cả đường về, mà các đường về cộng lại cũng bằng $15$. Hai vế cùng chứa $15$. Bỏ đi cả hai, phần còn lại phải chẵn: *số tiếng chuông cộng với số chuyến lấm bùn là một số chẵn*. Ở đây là $7+3=10$.

Trong lý lẽ này, $7$ và $11$ chẳng có gì đặc biệt. Ta cần ba điều: số vạch là số nguyên tố, để mỗi đường về xuất hiện đúng một lần, bước dài không chia hết cho số nguyên tố ấy, và bước dài là số lẻ. (Đi bước dài $33$ trên mặt mười một vạch thì chuyến nào cũng dừng ở phiến $0$, chẳng biết thêm được gì.) Giáo sư Abel bảo đây là **bổ đề Eisenstein**: số tiếng chuông chẵn thì là số chính phương, lẻ thì không.

## Người đi bằng bước chẵn

Oliver mê quả chuông quá, liền muốn thử câu hỏi ngắn nhất. Số $2$ có là số chính phương trên mặt này không? Cậu đi $2$, $4$, $6$, $8$ rồi $10$ phiến. Chuông im phăng phắc, mà không tiếng nào thì cũng là một số chẵn. Vậy $2$ là số chính phương, và cậu đi tìm căn của nó. Cậu tìm khá lâu.

![Hình 4. Bước dài hai phiến. Không chuyến nào tới được dây chuông, nhưng ba chuyến dừng trong đầm lầy.](figs/04-vi.svg)

Alice chỉ vào giày của cậu. Đã có ba lần lấm bùn, mà ba là số lẻ, nên $2$ không phải số chính phương. Bước dài thế nào thì bùn cũng nói đúng, còn chuông chỉ đúng khi độ dài của bước là số lẻ. Lý lẽ của ta hỏng ngay ở gạch đầu dòng thứ nhất trong ba gạch trên kia. Bước dài đã chẵn thì chiều dài chuyến nào cũng chẵn, bất kể số thứ tự chẵn hay lẻ.

## Những chấm nằm dưới một đường thẳng

Bùn làm được nhiều hơn thì cần gì đến chuông? Vì số tiếng chuông có thể viết ra mà không phải đi bước nào. Chuyến thứ $k$ dài $7k$, và cứ mỗi lần đủ mười một phiến thì chuông kêu một tiếng. Ta chia rồi bỏ phần dư. Có một dấu dành riêng cho việc này, hai cái ngoặc có chân: $\lfloor x\rfloor$ là số nguyên lớn nhất không vượt quá $x$. Vậy $\bigl\lfloor\frac{28}{11}\bigr\rfloor=2$, và số tiếng chuông của cả năm chuyến là

$$\Bigl\lfloor\tfrac7{11}\Bigr\rfloor+\Bigl\lfloor\tfrac{14}{11}\Bigr\rfloor+\Bigl\lfloor\tfrac{21}{11}\Bigr\rfloor+\Bigl\lfloor\tfrac{28}{11}\Bigr\rfloor+\Bigl\lfloor\tfrac{35}{11}\Bigr\rfloor=0+1+1+2+3=7.$$

Nhờ vậy ta đếm được cả trên những mặt đồng hồ chưa ai xây. Số $3$ có là số chính phương trên mặt $101$ vạch không? Phải đi $50$ chuyến. Cho đến chuyến $33$, chiều dài nhiều nhất là $99$, chuông không kêu. Từ chuyến $34$, dài $102$, đến chuyến $50$, dài $150$, mỗi chuyến kêu một tiếng. Tất cả có $17$ chuyến như thế. Mười bảy là số lẻ, vậy ở đó $3$ không phải số chính phương.

Tiếng chuông còn vẽ ra được nữa. Trên tấm bảng đá của mình, cứ mỗi tiếng chuông, bà Quennadom chấm một chấm phía trên số thứ tự của chuyến đi. Không chấm nào nằm cao hơn đường xiên trên bảng. Ở chỗ $k$, đường ấy cao đúng $\frac{7k}{11}$ vòng.

![Hình 5. Mỗi tiếng chuông là một chấm. Phía trên chuyến k, các chấm nằm ở mọi số nguyên dương dưới đường xiên.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Con đường đã đi.](figs/06-vi.svg)

::: {.verse}
**Chẵn và lẻ**

| Bùn đếm ba, chuông bảy,
| chẳng bên nào sai đâu.
| Chỉ hỏi chẵn hay lẻ
| thì hai bên như nhau.
|
| Chẵn: số chính phương đấy,
| lẻ thì không phải rồi.
| Bước dài chẵn, nhớ nhé:
| chỉ hỏi bùn mà thôi.
:::

Bà Quennadom treo tấm bảng lên đinh. Rồi bà nói trống không rằng trên đồi bên kia, có người chắc cũng có một tấm bảng. Người ấy đi trên mặt bảy vạch bằng những bước dài mười một, và các chấm cũng nằm dưới một đường xiên.

Oliver dựng nghiêng tấm bảng của bà. Rồi cậu đặt lại cho ngay và nhìn ra cửa sổ, về phía thửa ruộng chung nằm đâu đó dưới sương mù. Nếu cả hai ngọn đồi cùng đem tiếng chuông của mình trồng xuống một thửa ruộng thì chuyện gì sẽ xảy ra?

## Bí mật toán học

> **Phần nguyên:** $\lfloor x\rfloor$ là số nguyên lớn nhất không vượt quá $x$.
>
> **Bổ đề Gauss:** cho $p$ là số nguyên tố lẻ, $h=\frac{p-1}2$, và $p$ không phải ước của $a$. Nếu trong các số $a,2a,\ldots,ha$ có $\mu$ số chia cho $p$ được số dư lớn hơn $\frac p2$ thì $\left(\frac ap\right)=(-1)^\mu$.
>
> **Bổ đề Eisenstein:** nếu thêm điều kiện $a$ lẻ thì
> $$\left(\frac ap\right)=(-1)^T\qquad\text{với}\qquad T=\sum_{k=1}^{h}\Bigl\lfloor\frac{ka}p\Bigr\rfloor.$$
>
> **Vì sao:** $ka=p\lfloor\frac{ka}p\rfloor+r_k$, và các đường về, $r_k$ hoặc $p-r_k$, là những số từ $1$ đến $h$ theo một thứ tự nào đó. Vậy $T+\mu$ chẵn.

Ký hiệu $\left(\frac ap\right)$ không phải phân số. Nó bằng $1$ nếu $a$ là số chính phương trên mặt $p$ vạch (thặng dư bậc hai modulo $p$), bằng $-1$ nếu không phải. Chữ Hy Lạp $\mu$ (đọc là "muy") đếm số chuyến lấm bùn, còn $T$ đếm số tiếng chuông. Dấu $\sum$ bảo ta cộng tiếng chuông của mọi chuyến, từ $k=1$ đến $k=h$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Số chuyến lấm bùn $\mu$ | Đôi giày từ nửa xa trở về | Chẵn: số chính phương. Lẻ: không phải |
| Đường về | Các số từ 1 đến $h$ bị xáo thứ tự | Hiểu vì sao chỉ cần đi một nửa số chuyến |
| Số tiếng chuông $T$ | Quả chuông chẳng nhìn thấy ai | Cho cùng câu trả lời mà chỉ cần phép chia |
| Chỉ hỏi chẵn hay lẻ | Hai người đếm được 7 và 3, và cùng đúng | So sánh hai số đếm không bằng nhau |
| Bước dài phải lẻ | Chuông im mà giày lấm bùn | Biết khi nào được hỏi chuông |
| Chấm dưới đường xiên | Tấm bảng đá của bà Quennadom | Biến một tổng thành một bức tranh |

## Thử nghĩ xem

1. Có người đi những bước dài $9$ trên mặt $13$ vạch. Có mấy chuyến, bao nhiêu tiếng chuông, bao nhiêu chuyến dừng ở nửa xa? Vì sao chưa đi bạn đã biết $9$ có là số chính phương hay không?
2. Trên mặt mười một vạch, bước dài $18$ dừng ở đúng những phiến đá của bước dài $7$, vì $18=7+11$. Bây giờ bùn nói gì, chuông nói gì? Bên nào sai, và vì sao?
3. Trên một con đường có $9$ phiến đá, có người đi những bước dài $3$. Bốn chuyến đi dừng ở đâu, và phần nào trong lý lẽ của ta sụp đổ?

::: {.answers}
**Lời giải.** 1. Có sáu chuyến. Số tiếng chuông là $0+1+2+2+3+4=12$. Các chuyến dừng ở $9,5,1,10,6,2$, vậy có hai chuyến ở nửa xa. Hai số đều chẵn, và phải như thế, vì $9=3\cdot3$ là số chính phương trên mặt nào cũng được, miễn là $3$ không phải ước của số vạch. 2. Bùn vẫn nói ba, vì bùn chỉ hỏi chuyến đi dừng ở đâu. Còn chuông thì ở chuyến thứ $k$ kêu thêm $k$ tiếng, cả thảy thêm $15$ tiếng, thành $22$. Chuông sai: bước dài $18$ là số chẵn. 3. Chúng dừng ở $3$, $6$, $0$ và $3$. Các đường về là $3$, $3$, $0$ và $3$, không phải các số từ $1$ đến $4$ xếp lại. Số $9$ không phải số nguyên tố, và nó có thừa số chung $3$ với bước đi.
:::

## Ghi chú lịch sử

**Hai ngày sau một lá thư.** Năm 1807, Carl Friedrich Gauss biết được rằng ông LeBlanc, người đã ba năm viết thư cho mình về các con số, là một phụ nữ tên Sophie Germain. Ngày 30 tháng 4, ông gửi cho bà một lá thư trả lời dài. Trong thư có bổ đề về nửa xa, không kèm chứng minh. Mười hai ngày sau, ông kể với bạn là Olbers rằng lá thư ấy đã đưa ông trở lại với bài toán, và "chỉ hai ngày sau" ông tìm được "một chứng minh mới, rất gọn và ngắn" của luật ấy. Chứng minh này dựa trên bổ đề về những đôi giày lấm bùn, và được in năm 1808.

*Nguồn: R. Laubenbacher và D. Pengelley, "Voici ce que j'ai trouvé: Sophie Germain's grand plan to prove Fermat's Last Theorem", arXiv 0801.1809.*
