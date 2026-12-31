---
title: Cây gậy khúc côn cầu
form: 2
quote: "Ba mươi mốt lần tôi bị bỏ lại trên bến, và lần nào tôi cũng là nửa còn lại của quyết định."
by: "Một tay chèo không có thuyền"
---

Có ai bỏ quên một cây gậy khúc côn cầu trên bậc thang bến cảng, mà ở Thành phố những cây cầu thì chẳng ai chơi môn ấy. Hôm đó nước ròng, thêm hai bậc nữa nhô lên khỏi mặt nước. Cây gậy nằm chéo trên những viên đá ướt. Cán gậy đè lên các số $1$, $3$, $6$, $10$ và $15$, còn đầu gậy ngắn quặt sang phía bên kia, chạm vào viên đá mang số $35$.

Bà trông bậc thang chống chổi đứng nhìn, không đụng vào cây gậy. "Vừa khít," bà nói.

![Hình 1. Cây gậy khúc côn cầu trên bậc thang. Các số nằm dưới cán gậy cộng lại thành số nằm dưới đầu gậy.](figs/01-vi.svg)

Vừa khít thật, vì $1+3+6+10+15=35$. Hôm trước Alice đã cộng đúng năm viên đá ấy mà không nói được vì sao tổng lại cũng là một viên đá. Trên bậc thang bến cảng, mỗi số là tổng của hai số ngay trên nó, và các nhà toán học gọi bậc thang này là tam giác Pascal. Nhưng ở đây có tới năm số nằm trên một đường chéo, và chưa ai nói chúng có liên quan gì với nhau.

Alice và Oliver đặt thử cây gậy lên những đường chéo khác. Lần nào hai bạn cũng bắt đầu từ mép, đến cuối thì rẽ. $1+2+3+4=10$ đúng, $1+4+10=15$ cũng đúng. Rồi Oliver cho cán gậy bắt đầu muộn một viên, từ số $3$. Tổng là $3+6+10+15=34$, còn đầu gậy vẫn chạm số $35$. Vậy cán gậy phải bắt đầu từ mép, nếu không sẽ thiếu mất số $1$.

Các nhà toán học gọi đó là **hằng đẳng thức gậy khúc côn cầu**. Một **hằng đẳng thức** là một đẳng thức đúng với mọi số được phép thay vào, và ba ví dụ đúng chưa làm nên một hằng đẳng thức. Muốn có thì phải tìm ra lý do.

## Ba mươi lăm đội chèo trên bến

Viên đá mang số $35$ nằm ở bậc $7$, vị trí $3$. Vậy nó đếm số đội ba người lập được từ bảy tay chèo. (Bậc trên cùng là bậc $0$, và vị trí trên mỗi bậc cũng tính từ $0$.) Cả năm viên đá dưới cán gậy đều nằm ở vị trí $2$ trên bậc của mình. Ta gọi đường chéo như vậy là **đường chéo của vị trí $2$**.

Bà cụ gọi bảy tay chèo ra. Trên áo họ có số từ $1$ đến $7$. Họ lần lượt xếp thành đủ $35$ đội, còn Oliver ghi danh sách. Rồi Alice phải sắp danh sách cho gọn. Với mỗi đội, cô chỉ hỏi một điều: **số áo lớn nhất** là số mấy?

Thứ tự trong đội không quan trọng. Hãy lấy các đội có số áo lớn nhất là $5$. Người số $5$ có trên thuyền, còn người số $6$ và số $7$ thì không. Hai người kia lấy từ các số $1$ đến $4$, và chọn hai trong bốn người thì có $6$ cách. Số $6$ ấy cũng có trên bậc thang, ở bậc $4$, vị trí $2$, và đang nằm dưới cán gậy.

![Hình 2. Cả 35 đội, xếp theo số áo lớn nhất. Năm cột dài đúng bằng các số nằm dưới cán gậy.](figs/02-vi.svg)

| Số áo lớn nhất | Hai người kia lấy từ | Số đội |
|---|---|---|
| $3$ | $1,2$ | $1$ |
| $4$ | $1,2,3$ | $3$ |
| $5$ | $1,2,3,4$ | $6$ |
| $6$ | $1,2,3,4,5$ | $10$ |
| $7$ | $1,2,3,4,5,6$ | $15$ |

Số áo lớn nhất không thể là $1$ hay $2$, vì trên thuyền có ba người. Đội nào cũng có một số áo lớn nhất, và chỉ một mà thôi. Vậy mỗi đội đứng trong đúng một cột, và cả năm cột gộp lại là $35$ đội.

Đó chính là lý do, và lý do này không phụ thuộc vào số bảy. Thêm mỗi tay chèo là thêm một cột, và cán gậy dài ra. Với cán gậy nằm trên đường chéo của vị trí $2$, ta có:

$$\binom22+\binom32+\binom42+\binom52+\binom62=\binom73.$$

Nếu thuyền có bốn chỗ thì ngoài người mang số lớn nhất còn ba người nữa. Khi đó cán gậy nằm trên đường chéo của vị trí $3$, còn đầu gậy chỉ vào vị trí $4$.

::: {.verse}
**Một, ba, rồi sáu, rồi mười**

| Một, ba, rồi sáu, rồi mười,
| Thêm mười lăm nữa, bà cười: vừa hay.
| Đầu cong chạm xuống đá này,
| Ba mươi lăm đó, đã bày sẵn ra.
|
| Đội nào cũng hỏi: trong ba,
| Số nào lớn nhất thì ra cột nào.
| Đội ai cột nấy, đứng vào,
| Không ai đếm sót, lẽ nào đếm hai.
:::

Trên đường chéo của vị trí $1$, các viên đá ghi $1$, $2$, $3$, $4$, cứ thế tiếp tục. Ở đó, gậy cho ta tổng của những số nguyên đầu tiên. Cộng mọi số từ $1$ đến $100$ thì đầu gậy nằm ở bậc $101$, vị trí $2$, và số ở đó là $\frac{101\cdot100}2=5050$.

## Dưới tấm vải buồm

Cạnh tường bến cảng có một đống gì đó phủ tấm vải buồm cũ. Bà cụ kéo tấm vải ra. Đó là một hình chóp xếp bằng đạn đại bác, từ thời thành phố còn có kẻ thù. Mỗi lớp là một hình tam giác: trên cùng một viên, rồi ba viên, rồi sáu viên.

![Hình 3. Sáu lớp của hình chóp, nhìn từ trên xuống. Trong đống đạn, lớp nọ nằm chồng lên lớp kia.](figs/03-vi.svg)

Có tất cả bao nhiêu viên đạn? Lớp thứ ba có các hàng $1$, $2$ và $3$ viên, và $1+2+3=6$. Đó là một cây gậy trên đường chéo của vị trí $1$, đầu gậy chỉ vào số $6$ trên đường chéo của vị trí $2$. Lớp nào cũng là một tổng như thế. Vậy các lớp $1$, $3$, $6$, $10$, $15$, $21$ chính là sáu viên đá đầu tiên trên đường chéo của vị trí $2$.

Giờ hãy đặt cây gậy thứ hai lên sáu viên đá ấy. Đầu gậy chỉ vào bậc $8$, vị trí $3$, và ở đó là tổng số viên đạn:

$$1+3+6+10+15+21=56=\binom83=\frac{8\cdot7\cdot6}{3\cdot2\cdot1}.$$

Phân số ở cuối là công thức của chương 2: chọn lần lượt ba người, rồi chia cho $6$ cách xếp ba người ấy.

## Vẫn những đội chèo ấy

Sắp $35$ đội ấy theo kiểu khác thì được một hằng đẳng thức khác. Bà cụ biết thêm ba kiểu ghi danh sách nữa.

**Ai ở lại trên bến?** Chọn ba người đi cũng là chọn bốn người ở lại. Với đội gồm các số $2$, $3$ và $7$, bốn người ở lại là $1$, $4$, $5$, $6$. Mỗi đội có riêng bốn người ở lại, và mỗi nhóm bốn người ở lại ứng với một đội. Vậy $\binom73=\binom74$. Cũng vì thế, bậc nào của bậc thang đọc từ trái sang hay từ phải sang đều giống nhau.

**Ai cầm lái?** Bây giờ một trong ba người phải làm **người cầm lái**. Oliver chọn người cầm lái trước, có $7$ cách. Hai người kia lấy từ sáu người còn lại, có $15$ cách. "Vậy có $7\cdot15=105$ đội," cậu nói.

Nhưng chỉ có $35$ đội. Sai ở đâu? Trong danh sách của Oliver, đội gồm các số $2$, $3$ và $7$ xuất hiện ba lần: một lần số $2$ cầm lái, một lần số $3$, một lần số $7$. Cậu đã đếm các đội kèm theo người cầm lái. Những cặp ấy còn đếm được theo thứ tự khác, chọn đội trước rồi mới chọn người cầm lái, và được $35\cdot3$. Hai danh sách gồm cùng những cặp ấy, nên

$$3\cdot\binom73=7\cdot\binom62=105.$$

Vậy cái sai ấy lại dẫn từ viên đá này sang viên đá khác: từ số $15$ ở bậc $6$ ta được $\frac{7\cdot15}3=35$ ở bậc $7$.

![Hình 4. Một đội với ba người cầm lái. Bên trái: chọn đội trước. Bên phải: chọn người cầm lái trước. Ở đây chỉ vẽ số 7, sáu người kia cũng có 15 cặp mỗi người.](figs/04-vi.svg)

**Họ ở bờ nào?** Các tay chèo từ $1$ đến $4$ ở Bờ Trên, các tay chèo từ $5$ đến $7$ ở Bờ Dưới. Trên thuyền có mấy người Bờ Trên? Có thể không ai, một, hai hoặc ba người. Lấy một người Bờ Trên thì có $4$ cách, lấy hai người Bờ Dưới thì có $3$ cách. Mỗi cách bên này ghép được với mọi cách bên kia, nên ta nhân: $4\cdot3=12$.

| Từ Bờ Trên | Từ Bờ Dưới | Số đội |
|---|---|---|
| $0$ trong $4$ | $3$ trong $3$ | $1\cdot1=1$ |
| $1$ trong $4$ | $2$ trong $3$ | $4\cdot3=12$ |
| $2$ trong $4$ | $1$ trong $3$ | $6\cdot3=18$ |
| $3$ trong $4$ | $0$ trong $3$ | $4\cdot1=4$ |

![Hình 5. Lại 35 đội ấy, lần này chia thành bốn hình chữ nhật. Mỗi cạnh hình chữ nhật đếm số cách chọn ở một bờ.](figs/05-vi.svg)

Và $1+12+18+4=35$. Đó là **hằng đẳng thức Vandermonde**. Hai bờ có bao nhiêu người, thuyền có mấy chỗ, hằng đẳng thức này vẫn đúng.

## Con đường đã đi

![Hình 6. Đội gồm các số 2, 3 và 7 trong cả bốn danh sách.](figs/06-vi.svg)

Từ sáng đến tối vẫn là $35$ đội chèo ấy. Mỗi câu hỏi chia các đội thành những nhóm khác, và lần nào các nhóm gộp lại cũng phải đủ $35$ đội. Vì thế mỗi câu hỏi cho ta một đẳng thức.

Tối đến, nước triều dâng và cuốn cây gậy đi. Chẳng ai đến hỏi về cây gậy bao giờ. Alice nhìn những bậc còn khô. Cây gậy cộng dọc theo bậc thang. Thế còn những viên đá nằm cạnh nhau trên cùng một bậc? Liệu có thể cộng tất cả bằng một phép tính duy nhất không? Và nếu cứ cộng một viên lại trừ một viên thì sao?

## Bí mật toán học

> **Định nghĩa.** **Hằng đẳng thức** là đẳng thức đúng với mọi giá trị được phép của các chữ trong đó. Chứng minh bằng cách **đếm bằng hai cách** là đếm cùng một tập hợp theo hai cách rồi cho hai kết quả bằng nhau.
>
> **Tính đối xứng.** Với $0\le k\le n$ ta có $\binom nk=\binom n{n-k}$.
>
> **Người cầm lái.** Với $n\ge1$ và $k\ge1$ ta có
>
> $$k\binom nk=n\binom{n-1}{k-1}.$$
>
> **Gậy khúc côn cầu.** Với $0\le k\le n$ ta có
>
> $$\binom kk+\binom{k+1}k+\dots+\binom nk=\binom{n+1}{k+1}.$$
>
> **Vandermonde.** Với $m,n,r\ge0$ ta có
>
> $$\binom m0\binom nr+\binom m1\binom n{r-1}+\dots+\binom mr\binom n0=\binom{m+n}r.$$
>
> Ký hiệu $\binom nk$ đọc là "tổ hợp chập $k$ của $n$" và đếm số cách chọn $k$ người từ $n$ người. Nếu $k>n$ thì số ấy bằng $0$, nên dòng nào đòi một bờ góp nhiều người hơn số người bờ ấy có thì không thêm gì vào tổng. Trong hằng đẳng thức gậy khúc côn cầu, vế phải chọn $k+1$ người từ $n+1$ người. Nếu số lớn nhất của họ là $j+1$ thì $k$ người kia lấy từ $j$ người đầu, và ta được số hạng $\binom jk$. Trong hằng đẳng thức Vandermonde, một bờ có $m$ người, bờ kia có $n$ người, và thuyền có $r$ chỗ.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hằng đẳng thức nhờ phép đếm | Một danh sách, hai kiểu sắp xếp | Chứng minh đẳng thức mà không cần tính |
| Tính đối xứng | Người đi và người ở lại | Thay $\binom{20}{18}$ bằng $\binom{20}2=190$ |
| Gậy khúc côn cầu | Số áo lớn nhất | Cộng một đường chéo của bậc thang |
| Người cầm lái | Chọn đội trước, hay chọn người lái trước | Dẫn từ một viên đá sang một viên ở bậc kế tiếp |
| Vandermonde | Hai bờ, một chiếc thuyền | Tách một nhóm lớn thành hai nhóm nhỏ |

## Thử nghĩ xem

1. Alice sắp danh sách theo số áo lớn nhất. Nếu sắp theo số áo nhỏ nhất thì có gì thay đổi?
2. Vì sao $1+16+36+16+1$ là một số ở bậc $8$? Đó là bình phương của các viên đá ở bậc $4$. Gợi ý: cho mỗi bờ bốn tay chèo.
3. Vì sao $1+4+9+16$ là tổng của hai viên đá? Gợi ý: mỗi số chính phương là tổng của hai viên đá kề nhau trên đường chéo của vị trí $2$, chẳng hạn $4=1+3$, $9=3+6$ và $16=6+10$.

::: {.answers}
**Lời giải.** 1. Số áo nhỏ nhất có thể là $1$, $2$, $3$, $4$ hoặc $5$. Nếu là $1$ thì hai người kia lấy từ sáu người có số lớn hơn, được $15$ đội. Rồi lần lượt là $10$, $6$, $3$ và $1$. Vẫn những cột ấy theo thứ tự ngược lại, vì có thể đảo số áo: $1$ thành $7$, $2$ thành $6$. 2. Hãy chọn bốn trong tám người, mỗi bờ có bốn người. Nếu $k$ người ở Bờ Trên thì $4-k$ người ở Bờ Dưới, và số cách là $\binom4k\binom4{4-k}$. Theo tính đối xứng, hai thừa số bằng nhau, nên tích là một bình phương. Cộng lại được $\binom84=70$, và $1+16+36+16+1=70$. 3. Viết $1=0+1$ thì bốn số chính phương là $(0+1)+(1+3)+(3+6)+(6+10)$. Các số đứng đầu mỗi cặp cho $0+1+3+6=10$, các số đứng sau cho $1+3+6+10=20$. Cả hai đều là gậy khúc côn cầu, nên tổng bằng $\binom53+\binom63=10+20=30$. Bao nhiêu số chính phương liên tiếp kể từ $1$ cũng cộng được chính xác theo cách này.
:::

## Ghi chú lịch sử

**Đạn đại bác của ngài Walter.** Walter Raleigh hỏi nhà toán học Thomas Harriot mấy câu về những chồng đạn đại bác. Trên một bản thảo ghi ngày 12 tháng 12 năm 1591, Harriot lập một bảng để trả lời. Bảng cho biết phải xếp bao nhiêu viên ở đáy hình chóp khi biết tổng số đạn, với đáy tam giác, đáy vuông và đáy chữ nhật. Câu hỏi thứ hai đi theo chiều ngược lại: có sẵn hình chóp, hỏi trong đó có bao nhiêu viên. Harriot cũng trả lời được. Với hình chóp đáy tam giác, số ấy là một hệ số nhị thức, như ở đống đạn cạnh tường bến cảng.

*Nguồn: MacTutor, "Thomas Harriot", https://mathshistory.st-andrews.ac.uk/Biographies/Harriot/*

**Bốn bài báo.** Alexandre-Théophile Vandermonde chơi đàn vĩ cầm và mãi đến năm $35$ tuổi mới chuyển sang toán học. Năm 1771 ông được bầu vào viện hàn lâm ở Paris. Toàn bộ công trình toán học của ông là bốn bài báo trong các năm 1770 đến 1772. Ngày nay người ta biết đến ông nhiều nhất nhờ một định thức mang tên ông, và định thức ấy không hề có trong bài nào của bốn bài báo. Hằng đẳng thức về hai bờ sông cũng mang tên ông.

*Nguồn: MacTutor, "Alexandre-Théophile Vandermonde", https://mathshistory.st-andrews.ac.uk/Biographies/Vandermonde/*
