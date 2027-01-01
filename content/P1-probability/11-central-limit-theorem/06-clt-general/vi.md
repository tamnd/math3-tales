---
title: Những số hạng không giống nhau
form: 2
quote: "Người ta cân tôi chung với ba trăm quả táo rồi bảo táo không đáng kể. Táo giận lắm."
by: "Con bò béo"
---

Giữa chợ có một bàn cân nằm sát đất, rộng bằng cánh cửa kho thóc, và chiếc xe nào đến phiên chợ lớn cũng phải lăn qua đó. Chiếc xe tiếp theo chở 300 quả táo, 40 chiếc đèn và 60 con cá. Cây cầu nhỏ dẫn vào bãi chợ chịu được 120 kilôgam hàng, trên tấm biển đầu cầu ghi như vậy. Chiếc xe và người đẩy xe đã được tính riêng, và cân chỉ cho biết số kilôgam của hàng. Ông quản chợ không có thì giờ đem bốn trăm món ra cân từng món, nên ông hỏi đến ngọn đồi. Nhưng ngọn đồi của truyện 11.1 được làm cho vòng quay, và ở vòng quay thì lượt nào cũng có cùng một phân phối. Cá thì không phải đèn, mà ngay cả đèn cũng từ ba xứ chở về. Cộng táo, đèn và cá với nhau thì liệu còn được phép chờ một ngọn đồi không?

![Hình 1. Bàn cân lớn với chiếc xe chở táo, đèn và cá. Bốn trăm món đè lên cân, và chúng theo ba phân phối khác nhau.](figs/01-vi.svg)

Với mỗi loại hàng, ta biết đôi điều: cân nặng trung bình và độ lệch chuẩn của một món. Ta giả sử các món độc lập với nhau. Ở đây giả sử ấy hợp lý, vì chẳng con cá nào nặng thêm chỉ vì một chiếc đèn nặng thêm. Trung bình thì cộng lại được, và khi các món độc lập thì phương sai cũng cộng lại được. Cả hai quy tắc đều không hỏi các phân phối có giống nhau hay không.

| Hàng | Trung bình một món | Độ lệch chuẩn một món | Trung bình cả loại | Phương sai cả loại |
|---|---:|---:|---:|---:|
| 300 quả táo | 0,15 kg | 0,03 kg | 45 kg | 0,27 |
| 40 chiếc đèn | 1 kg | 0,2 kg | 40 kg | 1,60 |
| 60 con cá | 0,5 kg | 0,3 kg | 30 kg | 5,40 |
| cả xe | | | 115 kg | 7,27 |

Vậy độ lệch chuẩn của cả xe là $\sqrt{7{,}27}=2{,}70$ kilôgam. Đến mức 120 kilôgam còn dư 5 kilôgam, tức là $5/2{,}70=1{,}85$ độ lệch chuẩn. Nếu tổng có phân phối gần với ngọn đồi thì xác suất để một xe như thế quá nặng là 0,032, và cứ khoảng 31 xe thì cầu kêu cót két một lần.

## Khi không món nào quan trọng

Nhưng ta có quyền viết chữ "nếu" ấy không? Năm 1922, Jarl Lindeberg nêu ra điều kiện cho các số hạng có phân phối khác nhau. Điều kiện ấy đòi hai điều, và điều thứ nhất dễ nhớ: **không số hạng nào một mình đáng kể**. Trên xe của ta, một con cá có phương sai $0{,}3^2=0{,}09$, chỉ khoảng một phần 80 phương sai của cả xe. Điều thứ hai sẽ đến cùng chiếc bưu kiện ở phần dưới.

Nếu có một số hạng đáng kể thì sao? Alice đã gặp đúng chuyện ấy, vì phía sau xe có một con bò cũng bước lên theo. Chợ có hai con bò, con gầy nặng 300 kilôgam, con béo nặng 340 kilôgam, và trong sương chiều thì không phân biệt được con nào. Ta cho mỗi con xác suất 1/2. Bây giờ trên cân có 401 món. Trung bình là $115+320=435$ kilôgam, và riêng con bò đã đem đến phương sai $20^2=400$, chiếm 98% của cả tổng. Ngọn đồi có trung bình và độ lệch chuẩn ấy sẽ có đỉnh ở 435. Nhưng kim cân hầu như không bao giờ chỉ 435. Kim chỉ gần 415 hoặc gần 455.

![Hình 2. Chiếc xe và một con bò. Phân phối của tổng có hai ngọn đồi hẹp, mỗi con bò một ngọn. Đường đứt nét là ngọn đồi có đúng trung bình và độ lệch chuẩn, thế mà vẫn sai.](figs/02-vi.svg)

"Vậy là nhiều số hạng vẫn chưa đủ," Alice nói, và cô nói đúng. Khi một số hạng chiếm gần hết phương sai thì tổng có hình dáng gần như của chính số hạng đó.

Khó thấy hơn là khi số hạng quan trọng mỗi lúc một khác. Một con lừa đồ chơi đi trên một đường thẳng và gieo một đồng xu trước mỗi bước: mặt ngửa thì sang phải, mặt sấp thì sang trái. Nếu các bước dài 1, 2, 4 và 8, bước nào cũng dài hơn mọi bước trước cộng lại, thì bốn lần gieo có 16 kết quả, và 16 kết quả ấy dẫn tới 16 chỗ $-15,-13,\dots,13,15$, mỗi kết quả một chỗ khác nhau. Mỗi chỗ có xác suất 1/16. Kết quả phẳng như tấm ván. Đi thêm bước thì tấm ván dài ra, nhưng không bao giờ cong lên thành đồi, vì bước cuối luôn giữ ba phần tư phương sai. Nếu các bước dài 1, 2, 3, 4 và cứ thế tiếp tục, thì bước cũng dài dần, nhưng bước cuối ngày càng kém quan trọng.

| Số bước | Phần của bước cuối: 1, 2, 3, 4, ... | Phần của bước cuối: 1, 2, 4, 8, ... |
|---:|---:|---:|
| 4 | 53% | 75% |
| 10 | 26% | 75% |
| 100 | 3% | 75% |

(Với 1, 2, 3, 4 ta tính $16/(1+4+9+16)=16/30$, với 1, 2, 4, 8 thì được $64/85$.)

![Hình 3. Con lừa sau mười bước có độ dài từ 1 đến 10, và sau bốn bước có độ dài 1, 2, 4 và 8. Phân phối thứ nhất có đồi, phân phối thứ hai là tấm ván phẳng. Hai hình vẽ theo hai tỉ lệ khác nhau.](figs/03-vi.svg)

Điều thứ hai nói về những cú nhảy lớn mà hiếm. Bưu kiện của truyện 11.4 quay lại dưới một dạng khác. Vào ngày thứ $k$, bưu kiện đến với xác suất $1/k^2$, và đem theo khoản lời hoặc lỗ $k$ đồng, hai bên có xác suất bằng nhau. Phương sai của mỗi ngày là $k^2\cdot\frac1{k^2}=1$, vậy ngày nào cũng góp phần như ngày nào. Thế mà vẫn không có đồi, vì sau ngày thứ 100, xác suất để còn có bưu kiện nào đến nữa nhỏ hơn 0,01. Gần như toàn bộ phương sai nằm trong những cú nhảy hầu như không xảy ra. Vì vậy Lindeberg hỏi các cú nhảy lớn cỡ nào so với độ lệch chuẩn của cả tổng. Ta hãy gọi một cú nhảy là lớn nếu vượt quá một phần mười độ lệch chuẩn ấy, rồi so bưu kiện với một đồng xu mỗi ngày cho 1 hoặc $-1$.

| Số ngày | Độ lệch chuẩn của tổng | Một phần mười | Phần của các cú nhảy lớn, đồng xu | Phần của các cú nhảy lớn, bưu kiện |
|---:|---:|---:|---:|---:|
| 25 | 5 | 0,5 | 100% | 100% |
| 400 | 20 | 2 | 0% | 99,5% |
| 10 000 | 100 | 10 | 0% | 99,9% |

Sau 400 ngày, chỉ bưu kiện của ngày 1 và ngày 2 là nhỏ, còn 398 ngày kia đều có cú nhảy lớn. Điều kiện là thế này: **phần phương sai do các cú nhảy lớn góp vào phải tiến tới 0**, và không chỉ với mức một phần mười, mà cả với một phần trăm hay bất cứ phần nào khác. Đồng xu đạt, còn bưu kiện thì không. Nếu mọi cú nhảy đều nhỏ hơn một mức cố định trong khi độ lệch chuẩn của tổng lớn lên không dừng thì mọi sự đều ổn, và hàng của ta đúng là như vậy. Chứng minh nằm trong quyển P3, ở đây ta tạm tin.

::: {.verse}
**Bàn cân**

| Ba trăm quả táo trên cân,
| Thêm đèn, thêm cá, chẳng cần hỏi nhau.
| Trong sương bò bước lên sau,
| Táo kia vẫn nặng, còn đâu ai màng.
| Đồi do lũ nhỏ cùng mang,
| Món nào cũng nhẹ, ngổn ngang một kho.
| Hễ mà trong đám có bò,
| Kim cân chỉ kể chuyện bò mà thôi.
:::

## Kỵ sĩ cho chiếc móc trống

Trên tường phòng làm việc vẫn còn chiếc móc chẳng treo gì. Chiếc móc ấy là của phân phối mà ở đó số ngẫu nhiên lớn hơn $x$ với xác suất $1/x^3$. Phân phối này có trung bình và có phương sai, nhưng không có móc áo, vì $e^{tx}$ làm cho các số lớn nặng quá mức. Vậy tổng của những số như thế thì không có đồi sao?

Giáo sư Abel dẫn Alice và Oliver tới chiếc đu quay ngựa gỗ, chỉnh cho quay thật chậm, rồi đặt các phần của vòng quay trong chợ lên đó. Phần ghi $x$ chiếc bánh cưỡi ngựa đi một góc $t\cdot x$. Phần ghi 0 đứng yên ở cổng, phần ghi 1 đi một quãng ngắn, còn phần ghi 4 đi xa gấp bốn. Sau đó ta xem các kỵ sĩ đang ở đâu và lấy trung bình các vị trí. Với góc 45 độ, ba kỵ sĩ đứng ở $(1;0)$, một kỵ sĩ ở $(0{,}71;\,0{,}71)$ và một ở $(-1;0)$. Vị trí trung bình là $(0{,}54;\,0{,}14)$.

![Hình 4. Vòng quay của chợ trên đu quay, với t = 45 độ. Ba kỵ sĩ còn đứng ở cổng. Vị trí trung bình nằm trong vòng tròn.](figs/04-vi.svg)

Đó là **hàm đặc trưng**. Hàm này làm cùng một việc như chiếc móc áo, và cũng chỉ thuộc về đúng một phân phối. Kỵ sĩ của tổng $x+y$ đi một góc $tx$ rồi đi tiếp một góc $ty$, vậy với tổng thì các góc được cộng lại. Nhân số phức chính là như thế: các góc thì cộng, còn các khoảng cách tới tâm thì nhân. Vì vậy, với các số độc lập, ta nhân các vị trí trung bình. Hàm này còn có một lợi thế lớn. Dù $x$ lớn đến đâu, kỵ sĩ của số ấy cũng không rời khỏi đu quay, và vị trí trung bình bao giờ cũng nằm trong vòng tròn. Vậy phân phối nào cũng có hàm đặc trưng, kể cả phân phối của chiếc móc trống. Trong chứng minh ở truyện 11.5, cuối cùng chỉ còn lại phần chứa $s$ và phần chứa $s^2$, mà với hai phần này thì chỉ cần trung bình và phương sai hữu hạn. Vậy tổng các số của chiếc móc trống cũng có đồi. Định lý tổng quát ấy ta tạm tin (P3).

## Chiếc đèn lồng không có trung bình

Có phân phối nào mà tổng không bao giờ có đồi không? Cuối chợ có một chiếc đèn lồng treo trước một bức tường dài, cách tường đúng một bước. Gió xoay đèn, rồi đèn dừng ở một hướng nào đó, hướng nào cũng như hướng nào. Nếu đèn quay lưng vào tường thì ta lấy tia sáng phía sau, vì đèn có hai cửa sổ. Đốm sáng rơi trên tường ở vị trí $x$, đo bằng bước chân kể từ điểm đối diện. Với các góc lệch sang mỗi bên không quá 45 độ, $x$ nằm giữa $-1$ và 1, và đó là một nửa số góc. Nhưng nếu đèn chiếu gần như dọc theo tường thì đốm sáng nằm cách cả nghìn bước. Đó là phân phối Cauchy. Những chỗ xa có xác suất lớn đến mức phân phối này không có trung bình, và cũng không có phương sai hữu hạn.

![Hình 5. Chiếc đèn lồng trước bức tường. Các góc bằng nhau cho những đoạn tường mỗi lúc một dài.](figs/05-vi.svg)

Ở chương 10, Alice và Oliver đã học rằng trung bình thì sẽ ổn định dần. Vì vậy hai bạn ghi lại các đốm sáng và lấy trung bình của mọi đốm từ đầu đến lúc ấy. Hai bạn cũng ghi cả trung vị, tức là số đứng giữa hàng khi xếp các đốm theo thứ tự. Bảng dưới đây là một đêm dài mô phỏng, do máy chạy từ một điểm xuất phát cố định.

| Số lần thử | Trung bình của các đốm sáng | Trung vị của các đốm sáng | Trung bình của vòng quay |
|---:|---:|---:|---:|
| 1 | −0,15 | −0,15 | 4,00 |
| 10 | 0,73 | −0,11 | 2,20 |
| 100 | 0,91 | −0,15 | 1,12 |
| 1000 | 3,28 | −0,05 | 0,94 |

![Hình 6. Trung bình của n số đầu tiên. Vòng quay ổn định dần ở 1. Đèn lồng cứ bị một đốm sáng ở xa hất văng đi hết lần này đến lần khác.](figs/06-vi.svg)

Trung bình của vòng quay ổn định dần ở 1, còn trung bình của các đốm sáng thì không dừng ở đâu cả. Có thể tính ra điều này bằng đu quay. Người ta biết vị trí trung bình của một đốm sáng là $(e^{-|t|};\,0)$. Trong trung bình của $n$ đốm, góc của mỗi đốm nhỏ đi $n$ lần, và tích của $n$ thừa số $e^{-|t|/n}$ lại là $e^{-|t|}$. Vậy trung bình của $n$ đốm sáng có đúng cùng một phân phối như một đốm sáng. Với xác suất 1/2, trung bình ấy nằm cách điểm đối diện xa hơn 1, dù $n$ là 1 hay là một triệu. Ai phải đo bằng thứ dụng cụ như thế thì đừng lấy trung bình. Trung vị làm tốt hơn: một đốm ở xa không kéo lệch được trung vị, và khi có nhiều đốm thì trung vị tới gần số 0.

## Con đường đã đi

![Hình 7. Tổng nào có đồi, tổng nào không có.](figs/07-vi.svg)

::: {.verse}
**Chiếc đèn lồng**

| Đèn xoay theo ngọn gió,
| Đốm sáng chạy trên tường.
| Lúc ở ngay trước ngõ,
| Lúc cách mấy dặm đường.
|
| Hai bạn cộng rồi chia,
| Rồi lại cộng, chia mãi.
| Bên này, rồi bên kia,
| Trung bình không đứng lại.
|
| Nghìn đốm gần ngoan ngoãn,
| Một đốm bỏ đi xa,
| Trung bình liền lẽo đẽo
| Theo đốm ấy khỏi nhà.
:::

Cây cầu vẫn đứng vững. Ông quản chợ quay lại với cả một xe đơn hàng, vì hai ngày nữa là đến phiên chợ lớn, và ngay tối nay ông phải báo bác thợ bánh cần bao nhiêu bánh cho mười nghìn khách, lều trà cần bao nhiêu chiếc cốc. Ông đã có ngọn đồi, và ông biết khi nào thì tin được. Nhưng trung bình và độ lệch chuẩn của khách thì ông chỉ biết qua một trăm người. Từ đó làm sao viết được một đơn hàng?

## Bí mật toán học

> **Định lý giới hạn trung tâm.** Cho $X_1,X_2,\dots$ độc lập, cùng phân phối, có trung bình hữu hạn $\mu$ và phương sai hữu hạn $\sigma^2>0$. Khi đó $\dfrac{S_n-n\mu}{\sigma\sqrt n}$ hội tụ theo phân phối về phân phối chuẩn với trung bình 0 và độ lệch chuẩn 1. Không cần đến hàm sinh mômen. (Chứng minh ở P3, với $\psi(t)=\mathbb E\left[e^{itX}\right]$.)
>
> **Các số hạng có phân phối khác nhau (Lindeberg).** Cho $X_1,X_2,\dots$ độc lập, có trung bình $\mu_k$ và phương sai $\sigma_k^2$, và đặt $B_n^2=\sigma_1^2+\dots+\sigma_n^2$. Giả sử với mỗi $\varepsilon>0$, phần của phương sai $B_n^2$ do các cú nhảy có $|X_k-\mu_k|>\varepsilon B_n$ góp vào tiến tới 0. Khi đó
>
> $$\frac{S_n-(\mu_1+\dots+\mu_n)}{B_n}$$
>
> hội tụ theo phân phối về phân phối chuẩn với trung bình 0 và độ lệch chuẩn 1. Chỉ cần mọi $|X_k-\mu_k|$ đều nhỏ hơn một số cố định và $B_n\to\infty$ là đủ.
>
> **Một phân phối không có đồi (Cauchy).** Nếu $X_1,\dots,X_n$ độc lập và có hàm mật độ $\dfrac1{\pi(1+x^2)}$ thì trung bình $\dfrac{S_n}n$ có cùng hàm mật độ ấy, với mọi $n$.

Cách đọc các ký hiệu: $\psi$ (psi) là vị trí trung bình trên đu quay, viết thành một số phức, và $e^{itX}$ là chỗ của kỵ sĩ $X$. $B_n$ là độ lệch chuẩn của cả tổng, chính là số ta đã dùng cho chiếc xe. $\varepsilon$ (epsilon) là một phần nhỏ của độ lệch chuẩn ấy, chẳng hạn một phần mười như trong bảng: cú nhảy được coi là lớn nếu vượt quá phần đó của độ lệch chuẩn cả tổng.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Số hạng có phân phối khác nhau vẫn có thể cho đồi | Táo, đèn và cá trên một bàn cân | Các tổng thật của sai số, cân nặng và chi phí |
| Không số hạng nào một mình đáng kể | Con bò trong sương | Tìm phần lớn nhất trước khi dùng ngọn đồi |
| Phần của các cú nhảy lớn phải tiến tới 0 | Bưu kiện của ngày thứ k | Từng phần nhỏ thì vẫn chưa đủ |
| Bước dài gấp đôi cho tấm ván phẳng | Con lừa với 1, 2, 4, 8 | Chỉ nhiều số hạng thì chưa đủ |
| Phân phối nào cũng có hàm đặc trưng | Kỵ sĩ trên đu quay | Một định lý chỉ cần trung bình và phương sai |
| Không có phương sai thì có thể không có đồi | Đèn lồng trước tường | Đừng tin mọi trung bình, hãy thử trung vị |

## Thử nghĩ xem

1. Một bao đựng 100 quả hạch, mỗi quả có độ lệch chuẩn 1 gam, và một quả dưa có độ lệch chuẩn 50 gam. Quả dưa chiếm phần nào của phương sai? Có được dùng ngọn đồi cho cả bao không?
2. Cây cầu chỉ được kêu cót két ở một trong 1000 xe. Cầu phải chịu được bao nhiêu kilôgam? Diện tích bên phải số 3,09 dưới ngọn đồi là 0,001.
3. Chiếc hộp có tay quay của truyện 11.5 nhận hai bản, cộng lại rồi chia cho $\sqrt2$. Một chiếc hộp thứ hai thì chia cho 2. Chiếc hộp thứ hai làm gì với phân phối của đèn lồng?

::: {.answers}
**Lời giải.** 1. Quả dưa có phương sai 2500, còn các quả hạch gộp lại có 100, nên phần của quả dưa là $2500/2600$, khoảng 96%. Chỉ được dùng ngọn đồi nếu chính quả dưa có phân phối gần như thế. 2. $115+3{,}09\cdot2{,}70=123{,}3$ kilôgam. 3. Hộp trả lại phân phối y nguyên, vì một nửa tổng của hai đốm sáng chính là trung bình của chúng, và trung bình có cùng phân phối. Ngọn đồi không phải là hình dáng duy nhất trên đời còn lại được, nhưng là hình dáng duy nhất có phương sai hữu hạn.
:::

## Ghi chú lịch sử

**Phù thủy và Cauchy.** Đường cong $1/(1+x^2)$ đã được nghiên cứu khoảng 300 năm nay, và ở dạng xưa nhất thì mang cái tên lạ lùng "phù thủy Agnesi" (witch of Agnesi). Người đưa đường cong này vào việc nghiên cứu xác suất là Poisson, trong một bài báo năm 1824 về trung bình của các quan sát. Năm 1853, Cauchy lại dùng đến, cũng trong một bài báo về trung bình của các quan sát, và cái tên ở lại là tên ông. Trong cuốn sách về xác suất năm 1925, Paul Lévy viết "la loi de Cauchy".

*Nguồn: J. Miller và những người khác, Earliest Known Uses of Some of the Words of Mathematics, mục "Cauchy distribution", MacTutor, Đại học St Andrews.*
