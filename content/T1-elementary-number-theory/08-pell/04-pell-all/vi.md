---
title: Một hạt giống cho cả ngọn đồi
form: 2
quote: "Xin quý ông đừng đếm gạch trong lúc nhảy van."
by: "Điều 4, nội quy đêm hội mùa"
---

Không ai mua nổi một thửa ruộng rộng hơn cả mặt trời, nhưng còn hội mùa thì vẫn phải lo. Năm nào ông lão chủ trại cũng mở hội trên một sàn gạch vuông trước cửa nhà kho. Sàn ấy có một chỗ rắc rối. Nửa đầu buổi tối, nó là hình vuông. Đến giờ nghỉ, trong lúc ai cũng khát, người ta gỡ đúng những viên gạch ấy lên rồi xếp lại thành hình tam giác, hàng đầu một viên, hàng thứ hai hai viên, hàng thứ ba ba viên, cứ thế tiếp. Không được thừa viên nào, kẻo thế nào cũng có người vấp.

Ông lão có $36$ viên. Chúng xếp được thành hình vuông sáu nhân sáu, và cũng xếp được thành tam giác tám hàng, vì $1+2+3+4+5+6+7+8=36$.

![Hình 1. Vẫn 36 viên gạch ấy, trước giờ nghỉ và sau giờ nghỉ.](figs/01-vi.svg)

Nhưng năm nay cả thung lũng kéo đến, và ba mươi sáu viên thì ít quá. Phải đặt mua bao nhiêu viên để sàn vừa làm được hình vuông, vừa làm được hình tam giác? Có số nào tiếp theo không? Và làm sao biết mình không bỏ sót một số nhỏ hơn?

## Tám tam giác và một viên gạch

Oliver bảo một viên cũng là một cái sàn, hình vuông một viên và tam giác một viên. Bà công chứng viên chấp thuận, dù trên ấy chỉ một người nhảy được.

Cậu được giao việc xoay các tam giác qua lại để xem chúng ghép vào đâu. Hai tam giác bằng nhau ghép thành một hình chữ nhật, dài hơn rộng một viên. Chuyện ấy không mới. Nhưng rồi cậu xếp bốn hình chữ nhật như thế thành vòng, như cánh chong chóng, đầu hình này tựa vào sườn hình kia, và ở chính giữa còn lại một lỗ vừa đúng một viên gạch. Cả khối là một hình vuông.

![Hình 2. Tám tam giác ba hàng và một viên gạch màu cam ghép thành hình vuông cạnh 7. Mỗi tam giác có 6 viên, và 8 nhân 6 thêm 1 là 49.](figs/02-vi.svg)

Bao nhiêu hàng cũng làm được như vậy. Nếu tam giác có $n$ hàng thì cạnh hình vuông là $n+1+n=2n+1$. Vậy tám tam giác thêm một viên thành một hình vuông. Bây giờ, giả sử chính tam giác ấy cũng là một sàn vuông, có $m^2$ viên. Khi đó

$$(2n+1)^2=8\,m^2+1$$

Alice đặt cốc nước chanh xuống. Một hình vuông lớn hơn tám hình vuông bằng nhau gộp lại đúng một viên gạch! Lại là bản di chúc của ông lão, chỉ có điều số $8$ đứng vào chỗ số $61$. Viết $x$ thay cho $2n+1$ và $y$ thay cho $m$, ta được phương trình Pell $x^2-8y^2=1$.

Và đáp số nào cũng dùng được để lát sàn. Vì $x^2=8y^2+1$ là số lẻ nên $x$ lẻ, và $n=(x-1)/2$ là một số hàng nguyên.

Đáp số nhỏ nhất là $(3;\ 1)$, vì $9=8+1$, và nó ứng với cái sàn chỉ có một viên. Từ một đáp số ta có thêm đáp số khác. Ta lấy số $3+\sqrt8$ đứng sau cặp ấy rồi nhân nó với chính nó mãi:

| Lũy thừa của $3+\sqrt8$ | Cặp $(x;\ y)$ | Số hàng của tam giác | Cạnh hình vuông | Số viên |
|---:|---:|---:|---:|---:|
| 1 | $(3;\ 1)$ | 1 | 1 | 1 |
| 2 | $(17;\ 6)$ | 8 | 6 | 36 |
| 3 | $(99;\ 35)$ | 49 | 35 | 1225 |
| 4 | $(577;\ 204)$ | 288 | 204 | 41 616 |

Dòng thứ hai là cái sàn cũ, và dòng thứ ba là cái sàn tiếp theo. Người anh cả đi đặt mua $1225$ viên gạch.

## Người em út đi tìm

Từ $36$ đến $1225$ là một quãng dài. Người em út không ưng. Anh bảo biết đâu có một số vừa vuông vừa tam giác đang ngồi đâu đó ở giữa, trong bóng tối, mà chẳng ai hỏi đến. Tìm được nó thì đỡ tốn tiền cả nghìn viên gạch.

Nghi ngờ như vậy là phải. Ta đã lập một danh sách bằng phép nhân, mà danh sách lập theo một cách thì chưa chắc đã đủ mặt mọi số. Thế là anh cầm đèn, đẩy một xe gạch ra sau nhà kho. Anh thử $37$, rồi thử $38$.

::: {.verse}
**Người em út tìm sàn**

| Thử đến ba mươi bảy,
| Anh út nằm sấp xem.
| "Vuông rồi tam giác nữa,
| Thế nào chẳng có thêm!"
|
| Đến bảy trăm, trời sáng,
| Con gà gáy đầu hồi.
| Lúc thì vuông còn thiếu,
| Lúc tam giác thừa rồi.
|
| Hơn nghìn hai thì được,
| Anh nhảy cẫng reo vang.
| "Sao không nhân một cái?"
| Anh giữa hỏi nhẹ nhàng.
:::

Alice ở lại dưới gốc lê. Cô tìm cái sàn bị bỏ sót mà không cần đứng dậy.

## Dưới hạt giống không có ai

Trước hết, hãy đặt các đáp số lên một cây thước. Đứng sau mỗi cặp là một số, $x+y\sqrt8$. Cặp tầm thường $(1;\ 0)$ đứng ở vạch $1$, cặp $(3;\ 1)$ ở $5{,}83$, cặp $(17;\ 6)$ ở $33{,}97$, cặp $(99;\ 35)$ ở $197{,}99$. Trên cây thước này, mỗi bước là một phép nhân chứ không phải phép cộng, vì thế các vạch ấy cách đều nhau.

![Hình 3. Cây thước mà mỗi bước là nhân với 5,83. Nếu có người lạ đứng giữa hai vạch, phép chia sẽ đưa người ấy về khoảng giữa số 1 và hạt giống.](figs/03-vi.svg)

Bây giờ giả sử người em út đúng, và ở giữa hai vạch nào đó có một người lạ đang ngồi, chẳng hạn giữa $33{,}97$ và $197{,}99$. Gọi số của người ấy là $\beta$. Ta không biết $\beta$ bằng bao nhiêu. Nhưng ta biết làm gì với nó. Đáp số chia cho đáp số lại là một đáp số, vì chia cho $3+\sqrt8$ cũng là nhân với hình trong gương của nó, $3-\sqrt8$. Vậy ta chia người lạ cho $3+\sqrt8$, và người ấy lùi sang trái một bước. Ta chia lần nữa. Giờ thì có một đáp số nằm giữa $1$ và $5{,}83$.

Mà ở đó không có ai. Muốn biết vì sao, hãy nhìn một đáp số cùng với hình trong gương của nó. Cặp $(17;\ 6)$ cho $17+6\sqrt8=33{,}97$ và $17-6\sqrt8=0{,}03$. Tổng của hai số là $34$, tức hai lần $17$, còn hiệu là $33{,}94$, tức hai lần $6\sqrt8$. Tích của chúng là $1$.

Với người lạ cũng vậy. Số của người ấy lớn hơn $1$, nên hình trong gương, bằng $1$ chia cho số ấy, nằm giữa $0$ và $1$. Tổng là $2x$, hiệu là $2y\sqrt8$. Cả hai đều dương, nên $x$ và $y$ là số nguyên dương. Vậy $y$ ít nhất bằng $1$, và $x^2=8y^2+1$ ít nhất bằng $9$. Do đó $x$ ít nhất bằng $3$, và số $x+y\sqrt8$ ít nhất bằng $3+\sqrt8=5{,}83$. Giữa $1$ và $5{,}83$ không có đáp số nào.

Vậy là không có người lạ nào. **Mỗi đáp số đều là một lũy thừa của đáp số nhỏ nhất.** Người em út chỉ biết rằng trong quãng mình đã thử không có sàn nào. Alice biết điều đó cho cả cây thước dài vô tận, mà cô chẳng phải thử một số nào.

Với mọi $d$ không phải số chính phương, ta cũng lập luận được như thế. Bởi vậy, đáp số nhỏ nhất với $y>0$ được gọi là **nghiệm cơ bản**. Cả ngọn đồi mọc lên từ nó.

Điều này cũng giải quyết câu hỏi mà ngọn tháp để lại. Ở cuối các vòng, ngọn tháp cho thấy mọi đáp số. Các lũy thừa của đáp số nhỏ nhất cũng gồm đủ mọi đáp số. Vậy hai danh sách là một, với số $61$ cũng như với số $8$.

## Nhầm hạt giống

Đến đây người cháu thứ hai hỏi có dùng đáp số khác được không. Anh thích bắt đầu với $(17;\ 6)$ hơn, vì đó là cái sàn thời thơ ấu của anh.

Cứ để anh thử. Nhân $17+6\sqrt8$ với chính nó, ta được $577+204\sqrt8$. Đó là cái sàn $41\,616$ viên. Cái sàn $1225$ viên đã bị nhảy qua.

![Hình 4. Hàng trên là các lũy thừa của hạt giống (3; 1). Hàng dưới là các lũy thừa của (17; 6): cứ hai đáp số thì mất một.](figs/04-vi.svg)

Chứng minh hỏng ở chỗ nào? Lấy đáp số $(99;\ 35)$ chia cho $17+6\sqrt8$, chia xuống hết mức. Ta rơi vào $(3;\ 1)$, nằm giữa $1$ và $33{,}97$. Lần này thì dưới hạt giống có người ở. Tất cả dựa vào việc hạt giống là đáp số nhỏ nhất. Ai bắt đầu từ một đáp số khác thì chỉ được một phần ngọn đồi, mà trong danh sách của người ấy chẳng có gì báo cho biết điều đó.

## Sáu lần số cuối, trừ số đứng trước

Trong bảng còn một điều nữa, rất tiện cho ai không thích căn. Hãy nhìn cạnh của các hình vuông: $1;\ 6;\ 35;\ 204$. Sáu lần $6$ là $36$, bớt $1$ được $35$. Sáu lần $35$ là $210$, bớt $6$ được $204$.

Đây cũng không phải chuyện tình cờ. Viết $\varepsilon$, đọc là ép-xi-lon, thay cho hạt giống $3+\sqrt8$. Hình trong gương $3-\sqrt8$ của nó chính là $1/\varepsilon$. Cộng hai số lại thì căn triệt tiêu: $\varepsilon+1/\varepsilon=6$. Nhân hai vế với $\varepsilon$, ta được $\varepsilon^2+1=6\varepsilon$, tức là $\varepsilon^2=6\varepsilon-1$. Nhân thêm một lần $\varepsilon$ nữa, ta được $\varepsilon^3=6\varepsilon^2-\varepsilon$, và cứ thế tiếp. Lũy thừa nào cũng bằng sáu lần lũy thừa ngay trước nó, bớt đi lũy thừa trước đó nữa. Ở hai vế, phần không có căn phải bằng nhau, và số đứng trước $\sqrt8$ cũng phải bằng nhau. Vì thế quy tắc đúng riêng cho các $x$ và cũng đúng riêng cho các $y$.

| | trước đó | thứ nhất | thứ hai | thứ ba | thứ tư | thứ năm |
|---|---:|---:|---:|---:|---:|---:|
| $x$ | 1 | 3 | 17 | 99 | 577 | 3363 |
| $y$ | 0 | 1 | 6 | 35 | 204 | 1189 |

Cột cuối tính ra mà không cần căn. Nó là $6\cdot577-99$ và $6\cdot204-35$. Số sáu là hai lần số $3$ của hạt giống. Với $d$ khác, chỉ số này thay đổi: hạt giống $x_1+y_1\sqrt d$ và hình trong gương của nó có tổng là $2x_1$, nên ta lấy $2x_1$ lần số cuối.

Bây giờ ai cũng nói được người làm gạch có thể trông đợi gì ở trang trại này. Từ sàn này sang sàn sau, cạnh lớn lên khoảng $5{,}83$ lần, số viên gạch lớn lên khoảng $34$ lần. Dưới một triệu viên có bốn cái sàn, gồm $1$; $36$; $1225$ và $41\,616$ viên, và sẽ không bao giờ có ai phát hiện ra cái thứ năm ở đó.

![Hình 5. Các sàn vuông cạnh 1, 6 và 35, vẽ cùng một tỉ lệ. Sàn tiếp theo có cạnh 204.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Từ sàn nhảy đến danh sách đầy đủ.](figs/06-vi.svg)

Đến trưa, người em út đẩy xe trở về. Anh bảo đã tìm được một cái sàn, và nó có $1225$ viên. Tối hôm ấy người ta nhảy trên cái sàn đó, trước giờ nghỉ thì trong hình vuông, sau giờ nghỉ thì trong hình tam giác. Bà công chứng viên dùng đồng hồ báo thức để báo giờ nghỉ, hai lần. Trong tờ chương trình có in một bài thơ:

::: {.verse}
**Một hạt giống**

| Đồi kia một hạt đủ rồi,
| Miễn là hạt nhỏ nhất thôi, chớ quên.
| Ba cùng một, cứ nhân lên,
| Sàn to cứ thế nối liền sàn to.
|
| Giả như một số nằm co
| Giữa hai số ấy, chia cho xuống dần.
| Xuống qua hạt giống, đến gần,
| Nhìn quanh chẳng có dấu chân người nào.
|
| Chọn nhầm hạt thứ hai vào,
| Cứ hai sàn mất một, nào thấy đâu.
| Sáu lần số cuối, rồi sau
| Trừ đi số trước, cùng nhau ra sàn.
:::

Trong lúc mọi người ngồi nghỉ, giáo sư Abel nhắc rằng có những người đã biết đáp số cho sáu mươi mốt thửa ruộng từ rất lâu, trước khi có ai vẽ một ngọn tháp. Họ sống ở Ấn Độ, cách đây hơn tám trăm năm mươi năm, và họ cần ít bước hơn Alice. Họ làm thế nào?

## Bí mật toán học

> **Định lý.** Cho $d>0$ là số nguyên không phải số chính phương. Trong các nghiệm của $x^2-d\,y^2=1$ với $x,y>0$, gọi $(x_1;\ y_1)$ là nghiệm nhỏ nhất và đặt $\varepsilon=x_1+y_1\sqrt d$. Đó là **nghiệm cơ bản**.
>
> **1.** Các nghiệm với $x,y>0$ là đúng các cặp $(x_n;\ y_n)$ cho bởi
>
> $$x_n+y_n\sqrt d=\varepsilon^n,\qquad n=1,2,3,\ldots$$
>
> Mọi nghiệm, kể cả nghiệm mang dấu âm, là các số $\pm\varepsilon^n$ với $n$ là số nguyên bất kỳ.
>
> **2.** Với $(x_0;\ y_0)=(1;\ 0)$, các nghiệm thỏa mãn
>
> $$x_{n+1}=2x_1x_n-x_{n-1},\qquad y_{n+1}=2x_1y_n-y_{n-1}$$

Cách đọc các ký hiệu: $\varepsilon$, đọc là ép-xi-lon, là một số có chứa căn, và $\varepsilon^n$ là lũy thừa bậc $n$ của nó. "Nhỏ nhất" có thể hiểu là $x$ nhỏ nhất, $y$ nhỏ nhất hoặc $x+y\sqrt d$ nhỏ nhất. Cách nào cũng ra cùng một cặp, vì $x$ và $y$ cùng lớn lên với nhau. Số $n$ âm dẫn xuống dưới số $1$, đến những hình trong gương.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tám tam giác và một viên gạch | Hình vuông có lỗ ở giữa | Đổi câu hỏi về gạch thành phương trình Pell |
| Cây thước nhân | Các vạch cách đều nhau | Nhìn thấy mọi đáp số cùng lúc |
| Chia xuống đến hạt giống | Người lạ trượt dần sang trái | Chứng minh không sót đáp số nào |
| Nghiệm cơ bản | Hạt giống nhỏ nhất | Có đủ mọi đáp số, không bị nhảy cóc |
| $2x_1$ lần số cuối, trừ số đứng trước | Danh sách tự viết tiếp | Tính mà không cần căn |

## Thử nghĩ xem

1. Người em út không thấy sàn nào giữa $36$ và $1225$. Theo cách của mình, anh có chứng minh được rằng dưới một triệu chỉ có bốn cái sàn không? Anh có chứng minh được rằng có vô số sàn không?
2. Một hình vuông lớn hơn ba hình vuông bằng nhau đúng một viên gạch: đáp số nhỏ nhất là $(2;\ 1)$. Hãy tìm hai đáp số tiếp theo mà không dùng căn.
3. Vì sao việc chia người lạ xuống đến hạt giống bao giờ cũng dừng lại?

::: {.answers}
**Lời giải.** 1. Điều thứ nhất thì được, nếu rất kiên nhẫn, vì một triệu là số hữu hạn. Điều thứ hai thì không bao giờ, vì anh không thể đi đến cuối các số. Muốn vậy phải có một lý do, chẳng hạn phép nhân lần nào cũng cho một cái sàn lớn hơn. 2. Ở đây $2x_1=4$. Cặp tiếp theo là $(4\cdot2-1;\ 4\cdot1-0)=(7;\ 4)$, rồi đến $(4\cdot7-2;\ 4\cdot4-1)=(26;\ 15)$. Thử lại: $676-3\cdot225=1$. 3. Mỗi lần chia, số ấy nhỏ đi khoảng sáu lần, nói chung là $\varepsilon$ lần. Một số lớn hơn $1$, dù lớn đến đâu, sau hữu hạn lần chia như thế cũng xuống dưới $\varepsilon$.
:::

## Ghi chú lịch sử

**Những hình vuông biết làm tam giác.** Số nào vừa là số chính phương vừa là số tam giác? Câu hỏi này được hỏi đi hỏi lại nhiều lần, vì ai có một nắm sỏi cũng bắt đầu được. Năm 1730, Leonhard Euler chứng tỏ rằng có vô số số như thế. Sau những cái sàn của ta, danh sách đi tiếp với $1\,413\,721$ và $48\,024\,900$. Các lũy thừa của hạt giống $3+\sqrt8$ cho cạnh của hình vuông, còn số viên là bình phương của cạnh: $1189^2=1\,413\,721$.

*Nguồn: MathWorld, "Square Triangular Number".*

**Vẫn cầu thang ấy, từ hơn một nghìn năm trước.** Nhà thiên văn Ấn Độ Brahmagupta, viết sách vào năm 628, đã lấy phương trình với số $8$ làm một trong các ví dụ. Ông tìm một hình vuông mà lấy tám lần rồi thêm một thì lại thành hình vuông, và ông nêu các cạnh $1$; $6$; $35$; $204$ và $1189$. Đó chính là cạnh của những sàn nhảy trong truyện. Ông đi từ cạnh này sang cạnh sau bằng cách làm lễ cưới cho các cặp, hệt như ta đã làm. Còn việc danh sách không sót ai là một câu hỏi thứ hai, và để trả lời nó ta đã cần đến cây thước và người lạ.

*Nguồn: MacTutor, "Brahmagupta".*
