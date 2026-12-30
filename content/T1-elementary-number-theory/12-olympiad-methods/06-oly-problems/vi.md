---
title: Đủ cả mười hai
form: 2
quote: "Chuông có to đâu. Chỉ là cậu đứng đúng chỗ chuông kêu thôi."
by: "Bà Quennadom, người giữ chuông trên ngọn đồi thứ tư"
---

Oliver áp chiếc bánh xe số bảy vào một cái túi da rồi quay. "Trong này là gì thì là, cũng dừng ở bốn," cậu nói. Bà Quennadom thò tay vào túi, nhấc ra con mèo. Mèo có bốn chân, và đang không vui.

Bà Quennadom giữ quả chuông của ngọn đồi thứ tư. Bà đã già, đầu trùm khăn, chẳng tin mắt mấy mà rất tin tai. Phía trên bà buông xuống mười hai sợi dây chuông của tháp đồng hồ, sợi nào cũng bị một ổ khóa giữ lại. Trong túi, chỗ con mèo vừa nằm, có mười hai mẩu giấy ghi câu đố từ nhiều nước, mỗi ổ khóa một câu. Nếu mở được hết thì mười hai quả chuông có thể kêu cùng một lúc, điều mà trên các ngọn đồi này chưa ai từng nghe. Alice rút mẩu giấy thứ nhất, còn bà Quennadom nhắm mắt lại. "Đọc cho bà nghe," bà nói. "Trước hết bà muốn nghe xem nó thuộc loại nào."

Không mẩu giấy nào ghi tên dụng cụ cần dùng. Câu đố không mách cách giải, vậy nghe nó thì biết được gì?

![Hình 1. Dưới mái tháp. Bánh xe số bảy đã tìm ra con mèo có mấy chân, và mèo đã ra khỏi túi.](figs/01-vi.svg)

## Sợi dây thứ nhất

*Với những $n\ge1$ nào thì $2^n-1$ là bội của 7? Còn $2^n+1$ có khi nào là bội của 7 không?*

Thứ cần dùng đang đeo sẵn trên cổ Oliver. Cậu cho các lũy thừa của 2 lần lượt chạy qua bánh xe 7.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| $2^n$ | 2 | 4 | 8 | 16 | 32 | 64 |
| Dừng ở | 2 | 4 | 1 | 2 | 4 | 1 |

Sau ba bước, vòng đi trở về 1, rồi lặp lại. Vậy $2^n-1$ là bội của 7 khi $n$ là bội của 3, ngoài ra không có $n$ nào khác. Muốn $2^n+1$ là bội của 7 thì lũy thừa phải dừng ở 6, tức là còn thiếu một chỗ mới tròn vòng. Nhưng vòng đi này chỉ biết ba chỗ 2, 4 và 1. Câu trả lời thứ hai là không bao giờ, và ổ khóa thứ nhất bật ra.

![Hình 2. Các lũy thừa của 2 trên mặt số 7. Chúng đi từ 2 sang 4 rồi về 1, không bao giờ đặt chân lên 6.](figs/02-vi.svg)

Oliver hôn chiếc bánh xe. Cậu cầm mẩu giấy thứ hai, trên đó có số 1978, cho số ấy chạy qua bảy răng và tuyên bố rằng nó dừng ở 4. Nói thế là đúng, nhưng ổ khóa không nhúc nhích. Cậu áp bánh xe vào sợi dây thứ ba, vào cánh cửa, rồi lại vào con mèo.

::: {.verse}
**Bánh xe số bảy**

| Bánh xe cậu áp vào thừng,
| Rồi sang áp cửa, áp lưng con mèo.
| Xe dừng ở bốn, cậu reo:
| "Bốn là đáp số!" Mèo leo xuống thềm.
|
| Đúng rồi, chẳng phải bàn thêm:
| Bốn chân duỗi đó, ai xem cũng rành.
| Nhìn qua một cái thì nhanh,
| Cần chi bánh nọ xoay quanh cả ngày.
:::

Vì sao bánh xe lại hợp với sợi dây thứ nhất? Bà Quennadom đã nghe ra ở hai chỗ. Số chưa biết $n$ nằm ở số mũ, và câu đố hỏi về bội. Lũy thừa là một vòng đi quanh mặt số, nên điều đầu tiên cần hỏi là khi nào vòng đi ấy quay về. Còn số 7 thì ghi sẵn trên giấy. Đó là **dấu hiệu** của câu đố: số chưa biết đứng ở đâu, và người ta hỏi gì về nó. Dấu hiệu không cho ta lời giải. Nó cho ta câu hỏi đầu tiên.

## Sợi dây có đuôi

*Ba chữ số tận cùng của $1978^m$ và $1978^n$ giống nhau, với $1\le m<n$. Tổng $m+n$ nhỏ nhất là bao nhiêu?*

Các số chưa biết lại nằm ở số mũ, còn ba chữ số tận cùng là một chỗ trên mặt số có 1000 số. Vậy đây cũng là một vòng đi, và ta hỏi khi nào nó quay về. Nhưng một nghìn chỗ thì nhiều quá. Alice bắt đầu với một chữ số. Các lũy thừa của 1978 tận cùng bằng 8, 4, 2, 6, rồi lại 8, nghĩa là lũy thừa thứ năm có cùng chữ số tận cùng với lũy thừa thứ nhất. Với hai chữ số, cô viết kín một trang. Các lũy thừa tận cùng bằng 78, 84, 52, 56 và tiếp tục như thế, nhưng số 78 không trở lại lần nào. Số 84 thì trở lại, sau hai mươi bước nữa.

| Số chữ số | Số bước trước khi vào vòng | Độ dài của vòng | Cặp $m,n$ đầu tiên | $m+n$ |
|---:|---:|---:|---:|---:|
| 1 | 0 | 4 | 1; 5 | 6 |
| 2 | 1 | 20 | 2; 22 | 24 |
| 3 | ? | ? | ? | ? |

Đường đi này có hình số 6. Nó có một đoạn đuôi, mỗi chỗ chỉ bước qua một lần, và một cái vòng, đã vào thì đi quanh mãi. Với ba chữ số, có thể đoán đuôi dài 2 và vòng dài 100. Nhưng hai hàng trong bảng vẫn chưa chứng minh được gì. Lý do hiện ra khi ta lấy hiệu hai lũy thừa rồi đặt phần chung ra ngoài, với $k=n-m$:

$$1978^n-1978^m=1978^m\cdot(1978^k-1)$$

Ba chữ số tận cùng giống nhau khi hiệu này là bội của 1000, mà $1000=8\cdot125$. Vậy ta cần ba thừa số 2 và ba thừa số 5.

Thừa số thứ hai là số lẻ, vì nó kém một số chẵn một đơn vị. Cả ba thừa số 2 phải lấy từ $1978^m$. Vì $1978=2\cdot989$ chỉ chứa một thừa số 2 nên $m$ ít nhất bằng 3. Đó là cái đuôi.

Thừa số thứ nhất không có số 5 nào, nên cả ba thừa số 5 phải lấy từ $1978^k-1$. Trên bánh xe 5, các lũy thừa của 1978 dừng ở 3, 4, 2, 1. Thừa số 5 đầu tiên xuất hiện khi $k$ là bội của 4, và với $k=4$ thì chỉ có một. Từ đây ta lấy $1978^4$ làm cơ số. Số ấy hơn một bội của 5 đúng một đơn vị, đúng như quy luật của ông Karrdom đòi hỏi. Vậy mỗi thừa số 5 trong số mũ làm độ sâu tăng thêm một, ngoài ra không gì làm độ sâu tăng. Ta cần thêm hai, nên $k$ là bội của $4\cdot5\cdot5=100$. Đó là cái vòng.

![Hình 3. Con đường hình số 6 của 1978 trên mặt số 1000. Bước 1 và bước 2 là đuôi. Bước 103 rơi đúng vào chỗ của bước 3, ở số 352.](figs/03-vi.svg)

Vậy $m=3$, $n=103$, và tổng nhỏ nhất là 106. Dấu hiệu đã chỉ chỗ bắt đầu: hỏi xem khi nào vòng đi quay về. Giữa chừng lại hiện ra dấu hiệu thứ hai, một lũy thừa cao của 5, và nó hỏi đến độ sâu. Một câu đố có thể cần hai dụng cụ, dùng xong cái này mới đến cái kia.

## Ba miếng bánh

*Những số nguyên dương nào không có ước nguyên tố chung với bất kỳ số nào trong dãy $2^n+3^n+6^n-1$, với $n=1,2,3,\dots$?*

Câu này nghe qua chưa biết sẽ đi về đâu. Gặp trường hợp như thế thì cứ viết ra vài số đầu tiên.

| $n$ | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| Số trong dãy | 10 | 48 | 250 | 1392 | 8050 |
| Ước nguyên tố | 2; 5 | 2; 3 | 2; 5 | 2; 3; 29 | 2; 5; 7; 23 |

Đã có 2, 3, 5 và 7, còn thiếu 11. Oliver định ghi luôn 11 làm đáp số. Alice thì không chắc nó vắng mặt hay chỉ đến muộn. Số 7 đến ở $n=5$, kém 7 hai đơn vị. Số 5 có mặt ở $n=1$, nhưng cũng có ở $n=3$, kém 5 hai đơn vị. Vậy với 11, cô thử $n=9$, và số 11 ở đó thật: $10\,097\,890=11\cdot917\,990$. Số 11 còn đến sớm hơn một bước, vì $n=8$ cho $1\,686\,432=11\cdot153\,312$. Vậy $n=9$ không phải lần đầu, nhưng là lần chắc chắn có.

Chuyện gì xảy ra ở $n=p-2$? Lấy $p$ là một số nguyên tố lớn hơn 3. Theo định lý Fermat nhỏ, $2^{p-1}$ dừng ở 1 trên mặt số $p$, và $3^{p-1}$, $6^{p-1}$ cũng vậy. Ở $p-2$, ta còn cách đó một bước. Vậy $2^{p-2}$ đứng ở chỗ mà gấp đôi lên thì được 1. Trên mặt số 7, chỗ ấy là 4, vì $2\cdot4=8$. Số ấy đóng vai một phần hai. Tương tự, $3^{p-2}$ đóng vai một phần ba, trên mặt số 7 là số 5, còn $6^{p-2}$ đóng vai một phần sáu, ở đó là số 6.

Nửa cái bánh, một phần ba cái và một phần sáu cái gộp lại là tròn một cái bánh. Trên mặt số 7 thì $4+5+6=15$, tức là hai vòng trọn và thêm 1. Bớt đi 1 như trong dãy số thì còn 0.

![Hình 4. Một phần hai, một phần ba và một phần sáu gộp thành một cái bánh. Trên mặt số 7, ba miếng ấy là 4, 5 và 6, cộng lại thì dừng ở 1.](figs/04-vi.svg)

Với những số nguyên tố khác, ta nhân tất cả với 6 để không còn phân số:

$$6\cdot(2^{p-2}+3^{p-2}+6^{p-2}-1)=3\cdot2^{p-1}+2\cdot3^{p-1}+6^{p-1}-6$$

Vế phải dừng ở $3+2+1-6=0$. Vậy $p$ là ước của vế trái. Nó không phải ước của 6, nên nó là ước của số trong dãy. Mỗi số nguyên tố từ 5 trở lên đến chậm nhất là ở $n=p-2$, còn 2 và 3 thì có trong 48. Số nào tránh được cả dãy thì không thể có ước nguyên tố nào. Chỉ có số 1 là như thế.

## Bình phương thừa ra một

*Với những số nguyên $x\ge0$ nào thì $1+2^x+2^{2x+1}$ là số chính phương?*

| $x$ | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Giá trị | 4 | 11 | 37 | 137 | 529 | 2081 |
| Chính phương? | $2^2$ | không | không | không | $23^2$ | không |

"Không dùng bánh xe," Oliver nói, tay còn chưa chạm vào nó. Đã có lời giải thì không bánh xe nào cấm được. Bà Quennadom mở hé một mắt.

Dấu hiệu lần này là một bình phương đứng cạnh một tích. Nếu số ấy là $y^2$, ta chuyển số 1 sang vế kia. Bình phương bớt đi một thì bằng tích của hai số đứng hai bên $y$, và ta được

$$(y-1)(y+1)=2^x\cdot(1+2^{x+1})$$

Với $x=4$, đó là $22\cdot24=16\cdot33$. Bốn thừa số 2 của 16 được chia ra sao? Hai số 22 và 24 đều chẵn và cách nhau 2. Vì thế một trong hai số chỉ có đúng một thừa số 2. Số kia phải nhận hết phần còn lại, và quả nhiên $24=8\cdot3$ có ba.

![Hình 5. Hai số đứng cạnh 23, tách ra thành thừa số. Số 22 có một thừa số 2, số 24 có ba thừa số 2 còn lại.](figs/05-vi.svg)

Ta làm lại trường hợp $x=4$ theo từng bước, coi như chưa biết số 23.

1. Số bên cạnh có ba thừa số 2 là $8m$ với $m$ lẻ. Giả sử $y$ kém số ấy một đơn vị, tức là $y=8m-1$.
2. Khi đó $y^2-1=(8m-1)^2-1=64m^2-16m$, và số này phải bằng $16\cdot33$.
3. Chia cho 16, ta còn $4m^2-m=33$.
4. Vì $33=1+4\cdot8$ nên có thể viết $1+m=4\cdot(m^2-8)$. Với $m=3$ thì hai vế cùng bằng 4, và $y=8\cdot3-1=23$.

Với mỗi $x\ge3$ cũng như vậy. Số $y$ lẻ, một số bên cạnh có một thừa số 2, số bên kia có $x-1$ thừa số 2.

1. Số bên cạnh có nhiều thừa số 2 là $2^{x-1}m$ với $m$ lẻ. Giả sử $y$ kém số ấy một đơn vị, tức là $y=2^{x-1}m-1$.
2. Khi đó $y^2-1=2^{2x-2}m^2-2^xm$, và số này phải bằng $2^x\cdot(1+2^{x+1})$.
3. Chia cho $2^x$, ta còn $2^{x-2}m^2-m=1+2^{x+1}$.
4. Vì $2^{x+1}=2^{x-2}\cdot8$ nên ta gộp được hai số hạng chứa $2^{x-2}$:

$$1+m=2^{x-2}\cdot(m^2-8)$$

Vế trái tăng chậm theo $m$. Vế phải thì gần như là bình phương của $m$. Với $m=1$, vế phải âm. Với $m=3$ ta có $4=2^{x-2}\cdot1$, nên $x=4$ và $y=8\cdot3-1=23$. Với $m=5$, dấu ngoặc đã là 17 trong khi vế trái là 6, và từ đó trở đi dấu ngoặc càng bỏ xa.

Trong trường hợp kia, $y$ hơn số bên cạnh một đơn vị, $y=2^{x-1}m+1$. Vẫn bốn bước ấy cho vế trái là $1-m$. Với $m=1$, vế trái bằng 0 mà vế phải khác 0. Với $m$ lớn hơn, vế trái âm mà vế phải dương. Vậy trường hợp này không cho gì thêm. Các trường hợp $x=0$, $1$ và $2$ thì đã thử trong bảng. Vậy chỉ có $x=0$ và $x=4$.

![Hình 6. Hai vế khi chưa kể lũy thừa của 2. Chỉ ở m = 3 dấu ngoặc mới dương mà chưa quá lớn.](figs/06-vi.svg)

## Những gì nghe được

Đến lúc này thì ai cũng biết lắng nghe. Họ xếp những mẩu giấy còn lại theo dấu hiệu, xếp xong mới bắt tay giải.

| Nghe thấy | Hỏi trước tiên |
|---|---|
| Số chưa biết ở số mũ, và một bội | Khi nào vòng đi quay về? |
| Phải chia hết cho một lũy thừa cao của số nguyên tố | Số nguyên tố ấy nằm sâu đến đâu? |
| Hai số chưa biết bình phương lên, vai trò như nhau | Người song sinh là ai, có nhỏ hơn không? |
| Hết lần này đến lần khác cần số nguyên tố mới | Năm nay ai là gương mặt mới? |
| "Chứng minh rằng không bao giờ" | Bánh xe nào có khe hở? |
| Bình phương đứng cạnh một tích hay một lũy thừa | Có tách được thành hai thừa số không? |

Có hai mẩu là người quen cũ, một từ bức tường của ông Karrdom, một từ cánh cửa của bà Lennadom. Những mẩu khác thì mới, nhưng vài mẩu nghe giọng thấy quen. Ba câu cần cầu thang của những người song sinh, trong đó có một cầu thang đi xuống theo các số Fibonacci 8, 5, 3, 2, 1, mỗi số bằng tổng của hai số ngay sau nó. Theo cách đếm ở đây, trong mười hai câu có sáu câu mở bằng một dụng cụ, sáu câu cần hai. Có sáu ổ khóa mà truyện này không kể đã mở ra sao, đó là các câu năm 1981, 1986, 1999, 2000, 2003 và 2007. Câu năm 1986 đang chờ bạn ở phần Xưởng.

![Hình 7. Bản đồ mười hai câu đố, gọi tên theo năm. Sáu cột là sáu câu hỏi trong bảng trên, còn con số trong ô cho biết câu đố cần mấy dụng cụ. Cột bánh xe chỉ được đánh dấu khi khe hở quyết định. Ở câu năm 1964, bánh xe chỉ cho thấy khi nào vòng đi quay về. Lời giải khác có thể có dấu khác.](figs/07-vi.svg)

Bảng này có giới hạn. Dấu hiệu có thể dẫn sai lối, và nhiều câu đố không mang dấu hiệu nào trong sáu loại ấy. Khi đó vẫn còn những trường hợp nhỏ. Chỉ tốn giấy thôi, mà lại cho thấy điều cần phải chứng minh.

## Con đường đã đi

![Hình 8. Từ bánh xe số bảy đến ổ khóa cuối cùng.](figs/08-vi.svg)

::: {.verse}
**Mười hai sợi dây**

| Khóa này chờ hỏi một câu:
| Đi vòng mấy bước, về đầu chỗ xưa?
| Khóa kia hỏi: đã sâu chưa,
| Đếm từng thừa số còn chừa bên trong.
|
| Khóa tìm một cặp chung dòng,
| Khóa chờ mặt mới, khóa trông khe nào.
| Sáu dây chỉ một chìa vào,
| Sáu dây còn lại phải trao hai chìa.
|
| Con mèo chiếm cái túi kia,
| Nghe xong chẳng nói, mắt lia lên trần.
| Mẹo khôn mèo thuộc, chẳng cần
| Chìa nào cả: chớ đứng gần dây đu.
:::

Ổ khóa cuối cùng cần đến bánh xe, và Oliver được giao mở nó. Lần này phải dùng chiếc bốn răng. Khóa bật ra, mười hai sợi dây buông thõng. Bà Quennadom hất khăn cho hở tai, rồi mọi người cùng kéo. Quả thì nhanh, quả thì chậm, mỗi quả đi một vòng tròn của mình, và có một khoảnh khắc cả mười hai quả cùng ngân lên. Sau đó lặng đến mức nghe được cả tiếng con mèo. Alice vẫn cầm cái túi rỗng. Mười hai ngọn đồi đã hỏi họ, từ tiếng chuông đầu tiên trong sương cho đến căn phòng này. Nếu nghe tất cả như nghe một câu đố duy nhất thì suốt thời gian qua nó hỏi điều gì?

## Bí mật toán học

> **Định lý (đuôi và vòng).** Cho $1\le m<n$. Khi đó $1978^m\equiv1978^n\pmod{1000}$ khi và chỉ khi $m\ge3$ và $100\mid n-m$. Giá trị nhỏ nhất của $m+n$ là $3+103=106$.
>
> **Định lý (ba miếng bánh).** Với mỗi số nguyên tố $p\ge5$
>
> $$2^{p-2}+3^{p-2}+6^{p-2}\equiv1\pmod p$$
>
> Do đó mỗi số nguyên tố là ước của một số $2^n+3^n+6^n-1$ với $n\ge1$, và chỉ có số 1 nguyên tố cùng nhau với tất cả các số ấy.
>
> **Định lý (bình phương bớt một).** Các số nguyên $x,y$ thỏa mãn $1+2^x+2^{2x+1}=y^2$ là $(0,\pm2)$ và $(4,\pm23)$.

Cách đọc ký hiệu: $a\equiv b\pmod m$ đọc là "$a$ đồng dư với $b$ modulo $m$", nghĩa là $a$ và $b$ đứng cùng một chỗ trên mặt số $m$. Gạch đứng trong $100\mid n-m$ đọc là "là ước của". Hai số **nguyên tố cùng nhau** khi ước chung lớn nhất của chúng là 1. Chỗ đứng của $2^{p-2}$ là nghịch đảo của 2 modulo $p$, tức là số đóng vai $\frac12$. Vậy định lý thứ hai chính là $\frac12+\frac13+\frac16=1$, viết trên một mặt số. Trong định lý thứ ba, $x$ âm không cho nghiệm nào: với $x=-1$ vế trái bằng 2, còn với $x$ nhỏ hơn nữa thì nó nằm giữa 1 và 2.

Dưới đây là mười hai câu đố viết gọn. Mọi chữ cái là số nguyên dương, riêng $p$, $q$ là số nguyên tố.

| Năm, bài | Câu đố | Đáp số |
|---|---|---|
| 1964, 1 | $7\mid2^n-1$, và $7\mid2^n+1$? | $3\mid n$, và không bao giờ |
| 1978, 1 | $1978^m$ và $1978^n$, $m<n$, có ba chữ số cuối giống nhau: $m+n$ nhỏ nhất? | 106 |
| 1981, 3 | $(n^2-mn-m^2)^2=1$, $m,n\le1981$: $m^3+n^3$ lớn nhất? | $987^3+1597^3$ |
| 1986, 1 | $d$ khác 2, 5, 13: trong 2, 5, 13, $d$ có hai số $a,b$ mà $ab-1$ không chính phương? | luôn có |
| 1988, 6 | $\frac{a^2+b^2}{ab+1}$ là số nguyên | thì là số chính phương |
| 1990, 3 | $n^2\mid2^n+1$, $n>1$ | $n=3$ |
| 1999, 4 | $n^{p-1}\mid(p-1)^n+1$, $n\le2p$: những cặp $(n,p)$ nào? | $(1,p)$, $(2,2)$, $(3,3)$ |
| 2000, 5 | $n\mid2^n+1$ mà $n$ có đúng 2000 ước nguyên tố khác nhau? | có |
| 2003, 6 | Với mỗi $p$, có $q$ không là ước của số $n^p-p$ nào? | có |
| 2005, 4 | nguyên tố cùng nhau với mọi số $2^n+3^n+6^n-1$ | 1 |
| 2006, 4 | $1+2^x+2^{2x+1}=y^2$ (ở đây $x,y$ là số nguyên bất kỳ) | $(0,\pm2)$, $(4,\pm23)$ |
| 2007, 5 | $4ab-1\mid(4a^2-1)^2$ | thì $a=b$ |

Chương này đã chứng minh các câu của năm 1964, 1978, 1988, 1990, 2005 và 2006. Với những câu khác, bảng chỉ ghi đáp số, còn bản đồ ở Hình 7 cho biết có thể bắt đầu từ đâu.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Dấu hiệu của câu đố | Bà Quennadom nhắm mắt nghe | Chọn câu hỏi đầu tiên |
| Đuôi và vòng | Con đường hình số 6 của 1978 | Biết khi nào vòng đi lặp lại trên mặt số không nguyên tố |
| Hai dụng cụ cho một câu đố | Số 2 lấy ở thừa số này, số 5 ở thừa số kia | Đi tiếp khi dụng cụ thứ nhất dừng lại |
| Một phần hai trên mặt số | Ba miếng bánh, $4+5+6=15$ | Dùng phân số giữa các số dư |
| Bình phương bớt một | 22 và 24 ở hai bên 23 | Biến tổng thành tích |
| Trường hợp nhỏ | Số 11 đến muộn | Có một điều phỏng đoán để rồi chứng minh |

## Thử nghĩ xem

1. Hai chữ số tận cùng của $6^m$ và $6^n$ giống nhau, với $1\le m<n$. Tổng $m+n$ nhỏ nhất là bao nhiêu? Hãy tìm cái đuôi và cái vòng.
2. Trên mặt số 13, hãy tìm một phần hai, một phần ba và một phần sáu. Cộng lại được bao nhiêu? Từ đó suy ra 13 là ước của $2^n+3^n+6^n-1$ ở số $n$ nào?
3. Với mỗi câu sau, hãy nói bạn sẽ hỏi gì trước tiên, rồi trả lời. (a) Số 11 có khi nào là ước của $2^n+1$ không? (b) Số 4007 có là tổng của ba bình phương không? (c) Các số 1, 2, 5 là nghiệm của $x^2+y^2+z^2=3xyz$. Có nghiệm nào gồm 2, 5 và một số lớn hơn không?

::: {.answers}
**Lời giải.** 1. Ta cần $4\cdot25$ là ước của $6^m(6^k-1)$, với $k=n-m$. Các thừa số 2 đòi $m\ge2$. Số $6^k-1$ đã có một thừa số 5 khi $k=1$, nên muốn có hai thì $k$ phải là bội của 5. Tổng là $2+7=9$, và đúng là $6^2=36$, $6^7=279\,936$. 2. Đó là 7, 9 và 11, vì $2\cdot7=14$, $3\cdot9=27$ và $6\cdot11=66$ đều dừng ở 1. Tổng là $27=2\cdot13+1$, dừng ở 1. Điều này xảy ra ở $n=13-2=11$. 3. (a) Khi nào vòng đi quay về, và nó có qua chỗ 10 không? Có, $2^5+1=33$. (b) Bánh xe nào có khe hở? Bánh xe 8: tổng ba bình phương không bao giờ dừng ở 7, mà $4007=8\cdot500+7$. Vậy là không. (c) Người song sinh của 1 là ai? Hai nghiệm có tổng $3\cdot2\cdot5=30$, nên đó là 29, và 2, 5, 29 là một nghiệm.
:::

## Ghi chú lịch sử

**Bảy nước, rồi nhiều hơn.** Kỳ thi Olympic Toán học Quốc tế đầu tiên được tổ chức năm 1959 ở Romania, có bảy nước dự, từ Bulgaria đến Liên Xô. Năm 1964, Mông Cổ là nước đầu tiên ngoài châu Âu tham gia. Đó là năm của câu đố về số 7. Năm 2009, lần đầu tiên có hơn một trăm nước đến dự. Các đề bài đều ngắn, và không đề nào nói nó cần phương pháp gì. Cả mười hai mẩu giấy trong túi là những đề bài như thế, và các năm trên bản đồ là năm chúng được ra đề.

*Nguồn: Trang chính thức của Olympic Toán học Quốc tế, phần lịch sử, các mốc thời gian và đề thi từ 1959 đến 2009.*

**Cuốn sách về việc tìm lối vào.** George Pólya sinh ở Budapest. Khi rời châu Âu năm 1940, ông mang theo bản thảo một cuốn sách bằng tiếng Đức. Ông phải hỏi đến nhà xuất bản thứ tư mới có nơi chịu in bản tiếng Anh. Cuốn "How to Solve It" ("Giải một bài toán như thế nào?") sau đó bán được hơn một triệu bản và được dịch ra 17 thứ tiếng. Sách nói về cách người ta tìm ra lời giải, và gọi việc nghiên cứu ấy là *heuristic*, tức là thứ giúp cho việc khám phá. Một lời khuyên của ông chính là trang giấy một chữ số rồi hai chữ số của Alice: nếu không giải được một bài toán, hãy tìm một bài dễ hơn mà bạn giải được.

*Nguồn: J. J. O'Connor và E. F. Robertson, "George Pólya", MacTutor History of Mathematics.*
