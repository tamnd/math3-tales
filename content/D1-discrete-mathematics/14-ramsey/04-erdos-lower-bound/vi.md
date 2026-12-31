---
title: Một sơ đồ tốt mà chưa ai thấy
form: 2
quote: "Thẻ in xong cả rồi, thưa bà. Bà chỉ việc bỏ những tấm sai đi thôi."
by: "Ông thợ in, đứng cạnh 32 768 tấm thẻ"
---

Ông thợ in không biết người ta cần sơ đồ nào, nên ông in tất cả.

Đó là thứ Năm tuần thứ tư, và các thùng thẻ xếp từ bàn ăn ra tận chân cầu thang. Tòa thị chính nhờ bà chủ nhà lập sơ đồ cho vũ hội thành phố, mà ở vũ hội thì người ta vẫn sợ đúng một điều: quá nhiều người cùng một kiểu. Bà muốn tập trước với sáu vị khách và nỗi sợ nhóm bốn. Một sơ đồ cho sáu người có 15 nét, mỗi nét đỏ hoặc xanh. Nhân mười lăm thừa số 2 với nhau, $2\cdot2\cdots2$, ta có $2^{15}=32\,768$ sơ đồ. Ông thợ in đã làm cho mỗi sơ đồ một tấm thẻ, và không có hai tấm nào giống nhau.

Trong số ấy có tấm thẻ nào tốt không, tức là một tấm không có nhóm bốn cùng màu? Với sáu khách, ta có thể ngồi vào bàn mà vẽ ra một sơ đồ như vậy. Nhưng ở vũ hội thì chẳng ai vẽ nổi sơ đồ, cũng chẳng ai lật nổi hết các tấm thẻ. Vì thế tối nay bà chủ nhà ra một quy định: không ai được lục tìm thẻ tốt. Alice và Oliver phải tìm hiểu xem có thẻ tốt hay không, trong khi mọi nắp thùng vẫn đóng.

## Con dấu

Bà chủ nhà có một con dấu cao su khắc hình chiếc nĩa gãy. Oliver đề nghị lấy con dấu ấy đóng lên những tấm thẻ hỏng, hết nhóm khách này đến nhóm khách khác. Nắp thùng vẫn đóng, nên việc đóng dấu chỉ diễn ra trong đầu. Ta không cần nhìn thấy những tấm bị đóng dấu, chỉ cần biết có bao nhiêu tấm.

Lấy nhóm A, B, C, D. Nhóm này có sáu nét. Trên bao nhiêu tấm thẻ thì cả sáu nét ấy đều đỏ? Sáu nét đã định, còn chín nét kia đỏ hay xanh tùy ý, nên có $2^9=512$ tấm. Trên 512 tấm khác, cả sáu nét đều xanh. Tính cả hai màu, có $512+512=1024$ tấm thẻ mà nhóm này cùng một màu, và mỗi tấm trong đó được đóng một dấu.

![Hình 1. Nhóm A, B, C, D có sáu nét. Nếu cả sáu nét đều đỏ, chín nét xám vẫn tô tùy ý, nên có 512 tấm thẻ như vậy.](figs/01-vi.svg)

Khi đếm như thế, ta không hề dùng đến tên của khách. Vì thế nhóm bốn người nào cũng góp 1024 dấu. Có bao nhiêu nhóm bốn người? Chọn 4 trong 6 vị khách thì có $\binom64=15$ cách. Khi mọi nhóm đều đã đến lượt, số dấu là

$$15\cdot1024=15\,360.$$

Bây giờ ta so sánh. Có 32 768 tấm thẻ mà chỉ có 15 360 dấu. Cho dù mỗi dấu rơi vào một tấm riêng thì cũng chỉ có nhiều nhất 15 360 tấm bị đóng dấu. Nghĩa là ít nhất

$$32\,768-15\,360=17\,408$$

tấm thẻ không có dấu nào. Trên một tấm như thế, không nhóm bốn người nào cùng một màu. Thế là có sơ đồ tốt, mà nắp thùng vẫn đóng nguyên.

![Hình 2. Số thẻ và số dấu, vẽ theo cùng một tỉ lệ. Dấu không thể phủ hết thẻ.](figs/02-vi.svg)

Đây vẫn là nguyên lý Dirichlet, chỉ có điều đọc ngược lại. Nếu số chuồng nhiều hơn số bồ câu thì phải có chuồng bỏ trống.

Một tấm thẻ có thể mang nhiều dấu. Tấm thẻ toàn nét đỏ mang đủ mười lăm dấu. Vì vậy số thẻ hỏng ít hơn số dấu. Với ví dụ này, một chương trình nhỏ đã phá quy định của bà chủ nhà mà xem hết mọi tấm thẻ, và đếm được 10 284 tấm hỏng. Lý lẽ của ta không cần đến con số ấy.

![Hình 3. Ba tấm trong số các thẻ: một tấm không có dấu, một tấm có đúng một dấu của nhóm A, B, C, D, và tấm có mười lăm dấu.](figs/03-vi.svg)

::: {.verse}
**Thẻ và dấu**

| Thẻ nhiều hơn dấu rành rành,
|     Thế nào cũng sót tấm lành ở trong.
| Muốn tìm, phải lật từng chồng,
|     Còn xem có sót hay không, dễ mà!
| Thùng kia cứ đóng, ngồi nhà
|     So hai con số là ra tức thì.
:::

## Tính bằng tỉ lệ thì dễ hơn

Với bữa tiệc lớn hơn thì chẳng ai in nổi thẻ, nhưng ta có thể tính bằng tỉ lệ. Mỗi nhóm đóng dấu lên 1024 trong 32 768 tấm thẻ, tức là tỉ lệ $\frac1{32}$. Không cần thẻ ta cũng thấy được điều đó. Sáu nét của nhóm có $2^6=64$ cách tô, cách nào cũng xuất hiện trên số thẻ bằng nhau, và 2 trong 64 cách ấy là cùng một màu. Mà $\frac2{64}=\frac1{32}$. Các nét khác không ảnh hưởng gì, nên trong bữa tiệc nào thì tỉ lệ của mỗi nhóm bốn người cũng là $\frac1{32}$.

Từ đó ta có quy tắc cho mọi bữa tiệc. Cộng tỉ lệ của tất cả các nhóm lại. Nếu tổng nhỏ hơn 1 thì số dấu ít hơn số thẻ, và có một sơ đồ tốt.

| Số khách | Điều ta sợ | Số nhóm | Tỉ lệ của một nhóm | Tổng các tỉ lệ |
|---:|---|---:|---|---|
| 6 | 4 người cùng một kiểu | 15 | $2/2^6=1/32$ | $15/32$ |
| 7 | 4 người cùng một kiểu | 35 | $2/2^6=1/32$ | $35/32$ |
| 11 | 5 người cùng một kiểu | 462 | $2/2^{10}=1/512$ | $462/512$ |
| 32 | 10 người cùng một kiểu | 64 512 240 | $2/2^{45}=1/2^{44}$ | khoảng $1/272\,695$ |

Với bảy khách, tổng lớn hơn 1. Lúc này dấu nhiều hơn thẻ: 2 293 760 dấu cho 2 097 152 tấm thẻ. Có phải là không còn tấm thẻ tốt nào? Không phải, vì nhiều dấu có thể nằm trên cùng một tấm. Phép đếm chỉ không cho biết gì thôi. Từ thứ Năm tuần thứ hai, ta đã biết rằng đến 17 khách vẫn có sơ đồ tốt.

Dòng cuối cùng là dòng lạ nhất. Khách đông hơn, nhóm mà ta sợ cũng lớn hơn, thế mà tổng lại bé tí. Nhóm mười người có 45 nét, và hiếm lắm 45 nét mới cùng một màu. Cứ khoảng 272 695 tấm thẻ mới có một dấu. Cho nên có ai nhắm mắt rút một tấm thì hầu như lần nào cũng rút được sơ đồ tốt.

## Vũ hội thành phố

Ông thị trưởng đã mời cả thành phố lẫn các thị trấn xung quanh, và ai cũng nhận lời. Thế là có 1 048 576 vị khách, tức là $2^{20}$. Ở vũ hội, người ta sợ bốn mươi người cùng một kiểu. Bà chủ nhà có dám hứa với tòa thị chính rằng có một sơ đồ tốt không?

Trước hết là tỉ lệ của một nhóm. Bốn mươi vị khách có $\frac{40\cdot39}2=780$ nét, nên tỉ lệ của nhóm là $2/2^{780}=1/2^{779}$.

Sau đó là số nhóm. Ta chọn lần lượt bốn mươi vị khách. Mỗi lần có nhiều nhất $2^{20}$ khả năng, nên có nhiều nhất $(2^{20})^{40}$ danh sách. Bốn mươi lần hai mươi thừa số 2 là 800 thừa số 2, nên số ấy bằng $2^{800}$. Nhưng cùng bốn mươi người ấy lại có mặt trong nhiều danh sách, mỗi thứ tự một danh sách, mà số thứ tự là $40!=1\cdot2\cdot3\cdots40$. Vì thế có nhiều nhất $2^{800}/40!$ nhóm.

Bây giờ ta cộng các tỉ lệ lại, tức là nhân hai số với nhau:

$$\frac{2^{800}}{40!}\cdot\frac1{2^{779}}=\frac{2^{21}}{40!}$$

Trên tử là $2^{21}=2\,097\,152$. Dưới mẫu là một tích, mà riêng mười thừa số đầu đã cho 3 628 800, nên tổng nhỏ hơn 1. Thật ra tổng này bé tí, vì $40!$ có tới 48 chữ số. So với số thẻ, số dấu ít đến mức gần như mọi sơ đồ đều tốt.

![Hình 4. Phép đếm cho vũ hội. Hai lũy thừa khổng lồ của 2 triệt tiêu nhau gần hết, và số 40! ở mẫu quyết định kết quả.](figs/04-vi.svg)

Bà chủ nhà viết thư báo cho tòa thị chính rằng có một sơ đồ tốt. Đó là lá thư ngắn nhất của cả mùa vũ hội.

Với các số khác, ta cũng đếm như thế. Ở vũ hội người ta sợ 40 người cùng một kiểu và có $2^{20}$ vị khách, mà 20 là một nửa của 40. Vì vậy nếu sợ $k$ người cùng một kiểu, ta mời $2^{k/2}$ vị khách. Khi $k$ lẻ, đó là căn bậc hai của $2^k$, và ta lấy số nguyên ngay dưới số ấy.

| | Vũ hội | Số $k$ bất kỳ |
|---|---:|---:|
| Số khách | $2^{20}$ | $2^{k/2}$ |
| Số danh sách $k$ khách, nhiều nhất | $2^{40\cdot20}=2^{800}$ | $2^{k\cdot k/2}$ |
| Tỉ lệ của một nhóm | $2/2^{780}$ | $2/2^{k(k-1)/2}$ |
| Tổng các tỉ lệ, nhiều nhất | $2\cdot2^{20}/40!$ | $2\cdot2^{k/2}/k!$ |

Ở dòng cuối, trong 800 thừa số 2 có 780 thừa số bị triệt tiêu, còn lại 20. Cũng thế, trong $k\cdot k/2$ thừa số có $k(k-1)/2$ thừa số bị triệt tiêu, còn lại $k/2$. Tổng có luôn nhỏ hơn 1 không? Với $k=3$, tử là $\sqrt{32}$, khoảng 5,66, còn mẫu là 6. Với $k=4$, ta có 8 và 24. Mỗi khi $k$ tăng thêm 2, tử tăng gấp đôi, còn mẫu được nhân thêm hai thừa số, mỗi thừa số ít nhất là 4. Do đó mẫu luôn lớn hơn, và một bữa tiệc cỡ ấy không bao giờ đủ để buộc phải có $k$ người cùng một kiểu:

$$R(k,k)>2^{k/2}\qquad(k\ge3)$$

## Thế sơ đồ ấy ở đâu?

"Xin bà vui lòng gửi sơ đồ sang cho chúng tôi," tòa thị chính viết thư trả lời.

Alice thử vẽ một sơ đồ. Sơ đồ tốt nhất mà cô nói gọn được trong một câu là sơ đồ các câu lạc bộ. Người cùng câu lạc bộ thì quen nhau hết, người khác câu lạc bộ thì lạ nhau. Nếu sợ nhóm bốn, ta được phép có ba câu lạc bộ, mỗi câu lạc bộ ba hội viên. Bốn người quen nhau thì phải ở cùng một câu lạc bộ, mà câu lạc bộ nào cũng chỉ có ba người. Bốn người lạ nhau thì phải đến từ bốn câu lạc bộ, mà chỉ có ba thôi.

![Hình 5. Ba câu lạc bộ, mỗi câu lạc bộ ba người. Trong chín vị khách không có bốn người quen nhau, cũng không có bốn người lạ nhau.](figs/05-vi.svg)

Nói chung, $k-1$ câu lạc bộ, mỗi câu lạc bộ $k-1$ hội viên, cho ta một sơ đồ tốt với $(k-1)^2$ khách, và ai nhìn cũng thấy là tốt. Với những số nhỏ, cách này còn hơn phép đếm. (Với nhóm bốn, cách cộng các tỉ lệ cho 6 khách, còn công thức ngắn $2^{k/2}$ chỉ cho 4.) Nhưng ta hãy xem về sau thì thế nào.

| Điều ta sợ | Câu lạc bộ: sơ đồ vẽ ra được | Phép đếm: có sơ đồ tốt cho |
|---|---:|---:|
| 4 người cùng một kiểu | $3^2=9$ khách | $2^2=4$ khách |
| 10 người cùng một kiểu | $9^2=81$ khách | $2^5=32$ khách |
| 20 người cùng một kiểu | $19^2=361$ khách | $2^{10}=1024$ khách |
| 40 người cùng một kiểu | $39^2=1521$ khách | $2^{20}=1\,048\,576$ khách |

![Hình 6. Câu lạc bộ và phép đếm. Từ nhóm 16 người trở đi, phép đếm vượt lên trước.](figs/06-vi.svg)

Oliver lại có một ý khác. Nếu gần như mọi sơ đồ đều tốt thì cứ tung đồng xu cho từng nét. Sơ đồ có được như thế hầu như chắc chắn là tốt. Nhưng tòa thị chính cần một sơ đồ chắc chắn tốt, không có chữ "hầu như". Muốn vậy phải có người kiểm tra hết các nhóm bốn mươi người, mà số nhóm ấy có 193 chữ số. Người ta chưa biết cách nào làm việc này cho nhanh.

Có những quy tắc tốt hơn các câu lạc bộ, và một trong số đó mãi đến năm 2023 mới được tìm ra. Nhưng tính đến cuối năm 2026, theo chỗ ta biết, vẫn chưa có quy tắc nào nhanh chóng viết ra được những sơ đồ như thế cho mọi $k$, với số khách nhiều như phép đếm cho phép, kèm theo chứng minh rằng chúng tốt. Cũng chưa có chứng minh nào rằng quy tắc ấy không thể có. Lá thư vì thế vẫn để nguyên. Sơ đồ tốt cho vũ hội thì có, và gần như sơ đồ nào cũng tốt. Nhưng tòa thị chính không nhận được sơ đồ nào mà người ta biết chắc là tốt.

## Con đường đã đi

![Hình 7. Thẻ nhiều hơn dấu.](figs/07-vi.svg)

Ông thợ in khuân các thùng thẻ về. Bà chủ nhà đã chán các cặp khách, và bà quay sang chăm bộ đĩa sứ. Đĩa của bà có đánh số, và mỗi chiếc có viền đỏ hoặc viền xanh. Ở đây không có cặp nào, cũng không có nét nào, chỉ có những con số. Liệu các con số có tự gây ra rắc rối được không? Đó là câu chuyện tiếp theo.

## Bí mật toán học

> **Định lý (Erdős, 1947).** Giả sử $n$ và $k$ thỏa mãn
> $$\binom nk\cdot\frac2{2^m}<1\quad\text{với}\quad m=\binom k2.$$
> Khi ấy có thể tô các cạnh của $K_n$ bằng hai màu đỏ và xanh sao cho không có $k$ đỉnh nào mà mọi cạnh nối chúng cùng một màu. Nói cách khác, $R(k,k)>n$.
>
> **Chứng minh.** Gọi $N$ là số tất cả các cách tô màu. Một nhóm $k$ đỉnh có $m$ cạnh, nên nhóm ấy cùng một màu trong $N\cdot2/2^m$ cách tô. Mỗi cách tô hỏng được đếm ở ít nhất một nhóm. Do đó có nhiều nhất $\binom nk\cdot N\cdot2/2^m$ cách tô hỏng, và số này nhỏ hơn $N$. Phải có ít nhất một cách tô không hỏng.
>
> **Hệ quả.** Với $k\ge3$ ta có $R(k,k)>2^{k/2}$, vì khi $n\le2^{k/2}$ thì
> $$\binom nk\cdot\frac2{2^m}\le\frac{n^k}{k!}\cdot\frac2{2^m}\le\frac{2^{1+k/2}}{k!}<1.$$
>
> **Một sơ đồ vẽ ra được.** $R(k,k)>(k-1)^2$, với $k-1$ câu lạc bộ, mỗi câu lạc bộ $k-1$ đỉnh.

Cách đọc các ký hiệu: $\binom nk$ là số tổ hợp chập $k$ của $n$, tức là số nhóm $k$ đỉnh trong $n$ đỉnh, còn $\binom k2=\frac{k(k-1)}2$ là số cạnh trong một nhóm. $k!$ là tích của các số nguyên từ 1 đến $k$. Ở bước cuối ta dùng $\frac{k\cdot k}2-\frac{k(k-1)}2=\frac k2$. Nếu tổng bằng 1 hoặc lớn hơn thì định lý không cho biết gì.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đếm những cái hỏng | Mỗi nhóm đóng một dấu lên mỗi tấm thẻ hỏng | Chứng tỏ vẫn còn cái tốt |
| Đếm thừa cũng được | Tấm thẻ mang mười lăm dấu | Chỉ cần một phép đếm đơn giản |
| Tỉ lệ của một nhóm | 2 trong 64 cách tô sáu nét | Tính mà không cần in thẻ |
| Phép đếm cho mọi $k$ | Một triệu khách và nhóm bốn mươi người | Thấy số Ramsey lớn nhanh đến đâu |
| Có mà không cần ví dụ | Lá thư gửi tòa thị chính | Biết một vật tồn tại trước khi có trong tay |
| Câu lạc bộ | Ba câu lạc bộ, mỗi câu lạc bộ ba người | Có một sơ đồ vẽ ra được |

## Thử nghĩ xem

1. Có năm vị khách, và ta sợ nhóm bốn cùng màu. Có bao nhiêu tấm thẻ, bao nhiêu dấu, và ít nhất bao nhiêu tấm thẻ sạch?
2. Vẫn năm vị khách, nhưng giờ ta sợ bộ ba cùng màu. Tổng các tỉ lệ cho biết gì? Có sơ đồ tốt không?
3. Oliver nói: "Với bảy khách thì dấu nhiều hơn thẻ, nên tấm nào cũng có dấu." Sai ở chỗ nào?

::: {.answers}
**Lời giải.** 1. Năm người có 10 nét, nên có $2^{10}=1024$ tấm thẻ. Có 5 nhóm bốn người, mỗi nhóm góp $2\cdot2^4=32$ dấu. Tất cả là 160 dấu, và ít nhất 864 tấm thẻ sạch. 2. Có 10 nhóm ba người, mỗi nhóm có tỉ lệ $2/2^3=1/4$. Tổng là $10/4$, nên phép đếm không cho biết gì. Dù vậy, cái vòng và ngôi sao vẫn là một sơ đồ tốt. 3. Các dấu không nhất thiết nằm trên những tấm thẻ khác nhau. Tấm này mang nhiều dấu thì để lại tấm khác sạch.
:::

## Ghi chú lịch sử

**Một trăm đô la cho một quy tắc.** Paul Erdős công bố chứng minh này năm 1947. Với nhiều bài toán, ông bỏ tiền túi ra treo thưởng, và ở đây giải thưởng là 100 đô la. Muốn nhận giải, phải tìm được một quy tắc viết ra được sơ đồ tốt cho mọi $k$, và mỗi khi $k$ tăng thêm 1 thì số khách phải được nhân lên ít nhất $c$ lần. Ở đây $c$ là một số cố định lớn hơn 1, chẳng hạn 1,01 cũng được. Peter Frankl và Richard Wilson đã tìm ra những sơ đồ dựng từ các tập hợp. Số khách của chúng tăng nhanh hơn $k^2$, $k^3$ hay bất kỳ lũy thừa nào của $k$ với số mũ cố định, nhưng chưa nhanh bằng mức mà giải thưởng đòi hỏi. Bài tổng quan năm 2015 của David Conlon, Jacob Fox và Benny Sudakov cho rằng lời giải có vẻ còn rất xa. Năm 2023, Xin Li tìm ra một quy tắc cho số khách còn lớn hơn khi $k$ lớn. Tháng 12 năm 2026, ông viết rằng đó là những sơ đồ tốt nhất mà người ta biết cách viết ra, và chúng cũng chưa tới đích.

*Nguồn: D. Conlon, J. Fox và B. Sudakov, "Recent developments in graph Ramsey theory", trong Surveys in Combinatorics 2015, arXiv:1501.02474, và X. Li, arXiv:2303.06802 (2023) và arXiv:2611.32086 (2026).*
