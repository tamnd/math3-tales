---
title: Ba mươi buổi sáng, được mấy lần?
form: 2
quote: "Phố này được làm vua suốt đấy chứ, chỉ là chưa lần nào trúng hôm trong nhà có bánh."
by: "Cụ già nhất phố Đèn Lồng"
---

Vương miện của thị trấn này treo trên một cái móc trong nhà rút thăm, giữa chiếc ô và tờ lịch năm ngoái. Chiếc vương miện ấy rộng hơn cỡ đầu người ta một số, thành ra ai đội cũng xấu như nhau, và như thế là công bằng. Ở đây không ai sinh ra đã là vua. Mỗi sáng, bà thư ký giữ bình xắn tay áo, thò tay vào chiếc bình nâu to tướng, khuấy thật kỹ, rồi nhắm mắt rút một lá thăm bằng gỗ. Trong bình có 500 lá thăm, mỗi người trong thị trấn một lá. Bà đọc to cái tên, thả lá thăm trở lại rồi trao vương miện. Người ấy làm vua đến tối. Sáng hôm sau mọi việc lại từ đầu, và trong bình vẫn đủ 500 lá.

Vua chỉ có một bổn phận, mà lại được phép nhờ người khác làm hộ. Phố nào có vua thì hôm ấy phải nướng bánh vương miện. Bánh có ba tầng, đủ cho cả thị trấn ăn.

Cô bé Alice và cậu bạn Oliver đang ở trọ tại phố Đèn Lồng. Phố có mười người, vậy là có mười lá thăm trong bình, và chỉ có một cái chạn rất nhỏ. Tháng ở nhà rút thăm luôn có 30 buổi sáng, và đầu tháng thì phố phải đặt bột mì. Đúng hôm có vua mà nhà không có bột thì thật bẽ mặt. Còn đặt bột cho ba mươi chiếc bánh thì chỉ béo lũ chuột. Mười người đã cãi nhau về chuyện này từ bữa sáng.

![Hình 1. 500 lá thăm trong bình. Mười lá màu cam là của phố Đèn Lồng.](figs/01-vi.svg)

Oliver tính nhẩm một lát là xong. "Mười trên 500 là một phần năm mươi. Ba mươi buổi sáng là ba mươi lần một phần năm mươi, tức là sáu mươi phần trăm. Vậy xác suất để tháng này phố mình có vua là 60 phần trăm." Cậu đem việc rửa bát ra cược. Cậu nhân không sai. Nhưng có một chỗ khác sai, và muốn tìm ra chỗ ấy, ta cần một chiếc bình nhỏ hơn.

## Chén trà có ba lá thăm

Bà thư ký giữ bình không bao giờ cãi ai trước bữa trưa. Bà chỉ lấy một cái chén uống trà và bỏ vào đó ba lá thăm. Một lá vẽ chiếc đèn lồng, là của phố Đèn Lồng, hai lá kia là của người lạ. Rồi bà vẽ lên một dải giấy bốn ô liền nhau, mỗi ô dành cho một buổi sáng. Khuấy, rút, nếu là lá đèn lồng thì đánh dấu vào ô, thả lá thăm lại, rồi sang ô tiếp theo.

Trước hết phải nói rõ những gì có thể xảy ra. Mỗi sáng có ba lá thăm để rút, nên bốn buổi sáng có $3\cdot3\cdot3\cdot3=81$ cách diễn ra. Ba lá thăm sờ vào giống hệt nhau, lần nào cũng được khuấy kỹ, và không ai nhìn. Vậy không cách nào được ưu tiên, và ta coi 81 cách là có khả năng như nhau. Đây là một giả thiết về cái chén, và ta chỉ cần một giả thiết ấy.

Mỗi lần rút như thế gọi là một **phép thử Bernoulli**. Phép thử này chỉ có hai kết quả. Kết quả mà ta đếm gọi là **thành công**, kết quả kia gọi là **thất bại**. Hai chữ ấy chỉ có nghĩa như vậy, còn người phải nướng bánh có thể nghĩ khác. Xác suất của thành công ký hiệu là $p$. Với cái chén, $p=\frac13$.

Trong 81 cách, có bao nhiêu cách cho đúng hai lần có vương miện? Hai lần ấy có thể rơi vào những ô khác nhau, và có tất cả sáu dải:

![Hình 2. Sáu dải bốn ô có hai vương miện. Mỗi dải gộp bốn trong số 81 cách.](figs/02-vi.svg)

Hãy xem dải thứ nhất. Ô có vương miện chỉ có một cách, là rút trúng lá đèn lồng. Ô không có thì có hai cách. Vậy dải này có $1\cdot1\cdot2\cdot2=4$ cách, còn ở các dải khác thì vẫn những thừa số ấy, chỉ đứng theo thứ tự khác. Sáu dải, mỗi dải bốn cách, tất cả là 24.

| Số vương miện | Số dải | Số cách của mỗi dải | Số cách trong 81 |
|---:|---:|---:|---:|
| 0 | 1 | 16 | 16 |
| 1 | 4 | 8 | 32 |
| 2 | 6 | 4 | 24 |
| 3 | 4 | 2 | 8 |
| 4 | 1 | 1 | 1 |
| **Tổng** | **16** | | **81** |

![Hình 3. 81 cách, mỗi cách một ô vuông, xếp vào cột theo số vương miện.](figs/03-vi.svg)

Xác suất để có hai vương miện là $\frac{24}{81}$, khoảng $0{,}296$. Ta cũng có thể tìm ra số này mà không cần đếm cách. Ô có vương miện có xác suất $\frac13$, ô không có thì có xác suất $\frac23$. Lá thăm được thả lại và chén được khuấy lên, nên các phép thử **độc lập** với nhau: chuyện đã qua không làm thay đổi xác suất ở lần rút sau. Đã độc lập thì được phép nhân. Một dải có hai vương miện có xác suất $(\frac13)^2(\frac23)^2=\frac4{81}$, và có sáu dải như thế.

Cách làm này dùng được cho mọi dãy phép thử độc lập có số lần $n$ định trước và có cùng một $p$. Số dải gồm $n$ ô mà đúng $k$ ô có vương miện được viết là $\binom nk$, đọc là "tổ hợp chập $k$ của $n$". Gọi $X$ là số lần thành công. Phải đến lần rút cuối mới biết $X$ bằng mấy, và một số như thế gọi là **biến ngẫu nhiên**, như ở Chương 3. Ta viết $\mathbb{P}(X=k)$ để chỉ xác suất để $X$ bằng $k$. Khi đó

$$\mathbb{P}(X=k)=\binom nk\,p^k(1-p)^{n-k}$$

Bảng ghi đủ mọi giá trị của $X$ kèm xác suất của từng giá trị gọi là **phân phối** của $X$. Phân phối có dạng như trên là **phân phối nhị thức**, ký hiệu $\operatorname{Bin}(n,p)$. Các xác suất trong bảng cộng lại bằng 1, vì cách nào cũng có một số vương miện nhất định và được đếm ở đúng một dòng.

## Sáu mươi phần trăm của cái gì?

Với phố Đèn Lồng, $p=\frac{10}{500}=\frac1{50}$ và $n=30$. Chỉ có một dải không có vương miện nào, và xác suất của nó là $(\frac{49}{50})^{30}\approx0{,}545$. Muốn có hai vương miện, ta chọn hai trong 30 ô. Ô thứ nhất có 30 cách chọn, ô thứ hai còn 29 cách, và làm thế thì cặp ô nào cũng bị đếm hai lần. Vậy có $\binom{30}2=\frac{30\cdot29}2=435$ dải. Mỗi dải có xác suất $(\frac1{50})^2(\frac{49}{50})^{28}\approx0{,}000227$, và $435\cdot0{,}000227\approx0{,}099$. Các dòng khác cũng tính bằng công thức ấy. Để dễ hình dung, hãy nghĩ đến 1000 tháng được chia đúng theo các xác suất rồi làm tròn. Lịch thật thì chẳng bao giờ ngay ngắn được thế.

| Số vương miện trong tháng | Xác suất | Trong 1000 tháng | Số vương miện của các tháng ấy |
|---:|---:|---:|---:|
| 0 | 0,545 | 545 | 0 |
| 1 | 0,334 | 334 | 334 |
| 2 | 0,099 | 99 | 198 |
| 3 | 0,019 | 19 | 57 |
| 4 | 0,003 | 3 | 12 |
| 5 trở lên | 0,0003 | 0 | 0 |
| **Tổng** | **1** | **1000** | **601** |

Vậy trong 1000 tháng chỉ có 455 tháng phố có vua, chứ không phải 600. Hơn một nửa số tháng phố chẳng được gì.

Thế con số 60 của Oliver nằm ở đâu? Hãy nhìn cột cuối. Một nghìn tháng có 601 vương miện (nếu không làm tròn thì là 600), nhưng có những tháng lấy luôn hai, ba chiếc, và tháng khác phải chịu thiếu. Con số $0{,}6$ mà Oliver tìm được là **trung bình** của số vương miện trong một tháng. Cậu lại tưởng đó là xác suất để có ít nhất một chiếc. Thử thêm một lần nữa là thấy ngay hai thứ khác nhau. Với 100 buổi sáng, cách tính của cậu cho ra xác suất 200 phần trăm, trong khi trung bình 2 vương miện thì chẳng có gì lạ.

![Hình 4. 601 vương miện trong bảng rơi vào 455 tháng. Những tháng còn lại không có chiếc nào.](figs/04-vi.svg)

::: {.verse}
**Sáu phần mười chiếc vương miện**

| Nghe rằng được sáu phần mười,
| Bác làm bánh ngọt vừa cười vừa lo:
| Mũ vua ai cắt mà đo,
| Nửa vành, nửa ngọc, biết cho phần nào?
| Cả nguyên một chiếc mới trao,
| Phần nhiều các tháng ra vào tay không.
| Cộng nghìn tháng lại mà trông,
| Sáu phần mười ấy là công chia đều.
:::

Muốn tìm trung bình thì không cần đến bảng. Một buổi sáng đem lại 1 vương miện với xác suất $\frac1{50}$, còn lại là 0, nên trung bình của một buổi sáng là $\frac1{50}$. Trung bình của một tổng bằng tổng các trung bình, như ở Chương 4, vì thế 30 buổi sáng có trung bình $30\cdot\frac1{50}=0{,}6$. Nói chung, trung bình là $np$. Bước này không cần đến tính độc lập, chỉ cần sáng nào xác suất cũng là $\frac1{50}$.

## Lên bậc rồi xuống bậc

Vì sao các dòng trong bảng nhỏ đi nhanh thế? Hãy đi từ không có vương miện nào đến một chiếc. Dải trống biến thành 30 dải khác nhau, vì vương miện có thể nằm ở ô nào cũng được. Nhưng trong mỗi dải ấy, một thừa số $\frac{49}{50}$ đã đổi thành $\frac1{50}$, nên xác suất của nó chỉ còn $\frac1{49}$ so với trước. Gộp lại, ta phải nhân với $\frac{30}{49}\approx0{,}61$, và $545\cdot0{,}61$ thì vào khoảng 334.

Từ một lên hai vương miện, còn 29 ô trống. Nhưng làm như thế thì dải mới nào cũng bị đếm hai lần. Chẳng hạn, dải có vương miện ở ô 3 và ô 8 có thể sinh ra từ dải chỉ có ô 3, mà cũng có thể từ dải chỉ có ô 8. Do đó thừa số chỉ là $\frac{29}{2}\cdot\frac1{49}\approx0{,}30$. Khi đã có $k$ vương miện thì còn $30-k$ ô trống. Dải mới có $k+1$ vương miện, chiếc nào cũng có thể là chiếc đến sau cùng, nên dải ấy bị đếm $k+1$ lần. Thừa số của bước này là

$$\frac{30-k}{k+1}\cdot\frac1{49}$$

Cứ mỗi bước, tử số nhỏ đi và mẫu số lớn lên, nên thừa số giảm dần. Thừa số còn lớn hơn 1 thì các cột còn cao lên, sau đó thì thấp xuống. Vì thế một phân phối nhị thức chỉ leo đến chỗ cao nhất một lần, rồi từ đó chỉ đi xuống. Nếu có thừa số đúng bằng 1 thì hai cột cạnh nhau cùng cao nhất. Với phố Đèn Lồng, ngay thừa số đầu tiên đã nhỏ hơn 1. Còn nếu một phố chiếm nửa thị trấn thì $\frac1{49}$ sẽ thành 1, và các cột sẽ leo lên tới 15 vương miện.

![Hình 5. Ba phố to nhỏ khác nhau và cùng 30 buổi sáng. Một phần mười số thăm là 50 lá, một nửa là 250 lá.](figs/05-vi.svg)

## Lệch khỏi trung bình bao xa?

Một biến ngẫu nhiên thường lệch khỏi trung bình bao xa? Chương 4 lấy khoảng cách đến trung bình, bình phương lên, rồi lấy trung bình của các bình phương ấy. Đó là phương sai, và căn bậc hai của phương sai là độ lệch chuẩn. Với một buổi sáng, khoảng cách ấy là $1-p$ với xác suất $p$, và là $p$ với xác suất $1-p$. Phương sai là $p(1-p)^2+(1-p)p^2=p(1-p)$, vì $(1-p)+p=1$. Khi các buổi sáng độc lập thì được phép cộng các phương sai, như Chương 4 đã chỉ ra, và tổng là $np(1-p)$. Với một tháng, đó là $30\cdot\frac1{50}\cdot\frac{49}{50}=0{,}588$, căn bậc hai vào khoảng $0{,}77$. Khi số buổi sáng tăng lên, có một chuyện lạ:

| Số buổi sáng | Trung bình của số vương miện | Độ lệch chuẩn của số vương miện | Độ lệch chuẩn của tỉ lệ |
|---:|---:|---:|---:|
| 30 | 0,6 | 0,77 | 0,0256 |
| 120 | 2,4 | 1,53 | 0,0128 |
| 3000 | 60 | 7,7 | 0,0026 |

Tỉ lệ ở đây là số vương miện chia cho số buổi sáng, và trung bình của tỉ lệ luôn là $\frac1{50}=0{,}02$. Số buổi sáng gấp một trăm lần thì độ lệch của số vương miện chỉ gấp mười, vì căn bậc hai của 100 là 10. Độ lệch của tỉ lệ khi ấy lại nhỏ đi mười lần. Thành ra càng lâu, phố càng khó đoán đúng số vương miện, mà lại càng biết chắc tỉ lệ của mình.

![Hình 6. Dải rộng một độ lệch chuẩn về mỗi phía của trung bình, bên trái là số vương miện, bên phải là tỉ lệ.](figs/06-vi.svg)

## Chiếc bình phải giữ lời

Phân phối nhị thức đòi ba điều: số phép thử định trước, lần nào cũng cùng một xác suất, và các phép thử độc lập. Điều nào cũng có khi không được giữ.

| Ta đếm | Thiếu điều gì |
|---|---|
| Số vương miện của phố, nhưng thăm rút rồi để ngoài | Xác suất đổi sau mỗi lần rút: phố vừa được vua thì chỉ còn $\frac9{499}$ |
| Số buổi sáng có mưa trong tháng | Hôm nay mưa thì biết thêm được đôi điều về ngày mai, vậy các phép thử không độc lập |
| Số buổi sáng phải chờ đến lần đầu có vua | Số phép thử không định trước |

Chiếc bình ở nhà rút thăm giữ đủ cả ba lời hứa. Phố Đèn Lồng xem lại bảng một lần nữa. Có bột cho một chiếc bánh thì yên tâm trong $545+334=879$ trên 1000 tháng, có bột cho hai chiếc thì trong 978 tháng. Phố đặt bột cho hai chiếc.

Tháng ấy phố chẳng có vua lần nào. Cả phố ăn bánh rán suốt mấy tuần, và không ai tiếc chỗ bột, vì trong 1000 tháng như thế có đến 455 tháng cần dùng. Oliver rửa bát. Con số 60 phần trăm của cậu vẫn sai, dù tháng ấy phố có vua hay không.

## Con đường đã đi

![Hình 7. Các bước của truyện này, từ một lần rút thăm đến ba lời hứa của chiếc bình.](figs/07-vi.svg)

::: {.verse}
**Những dải giấy**

| Hai vua thì mấy dải?
| Mỗi dải nặng bao nhiêu?
| Đem hai số nhân lại
| Thì rõ ít hay nhiều.
|
| Trung bình chẳng đếm dải,
| Mỗi ngày góp một phần.
| Ba mươi phần cộng lại,
| Độc lập cũng không cần.
|
| Nhưng xem xong phải trả,
| Khuấy kỹ mỗi ban mai.
| Giữ lại dù một lá,
| Dải nào cũng cân sai.
:::

Lần này người ta định trước ba mươi buổi sáng rồi đếm vương miện. Oliver, hai tay ngâm trong chậu nước, thấy làm ngược lại mới phải. Cậu chỉ muốn một chiếc vương miện, chiếc của chính cậu, và muốn đếm số buổi sáng. Phải chờ bao lâu thì mới được làm vua?

## Bí mật toán học

> **Phép thử Bernoulli.** Phép thử có hai kết quả. $X=1$ (thành công) có xác suất $p$, còn $X=0$ (thất bại) có xác suất $1-p$. Khi đó $\mathbb{E}[X]=p$ và $\operatorname{Var}(X)=p(1-p)$.
>
> **Phân phối nhị thức.** Gọi $X$ là số lần thành công trong $n$ phép thử độc lập có cùng xác suất thành công $p$. Khi đó $X$ có phân phối $\operatorname{Bin}(n,p)$, và với $k=0,1,\dots,n$
>
> $$\mathbb{P}(X=k)=\binom nk p^k(1-p)^{n-k}$$
>
> **Kỳ vọng và phương sai.** $\mathbb{E}[X]=np$ và $\operatorname{Var}(X)=np(1-p)$. Tỉ lệ $X/n$ có trung bình $p$ và độ lệch chuẩn $\sqrt{p(1-p)/n}$.
>
> **Một bước.** Với $0<p<1$ và $k<n$
>
> $$\frac{\mathbb{P}(X=k+1)}{\mathbb{P}(X=k)}=\frac{n-k}{k+1}\cdot\frac p{1-p}$$
>
> Thừa số này lớn hơn $1$ thì phân phối còn đi lên, nhỏ hơn $1$ thì đi xuống.

Cách đọc các ký hiệu: số $\binom nk$ cho biết có bao nhiêu cách chọn $k$ ô trong $n$ ô, và bằng $\frac{n!}{k!\,(n-k)!}$, với $n!=1\cdot2\cdots n$ và $0!=1$. Chữ $\mathbb E$ là kỳ vọng, và kỳ vọng với trung bình ở đây là một, dù chẳng tháng nào có $0{,}6$ vương miện. $\operatorname{Var}$ là phương sai.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phép thử Bernoulli | Rút một lá thăm, có vương miện hay không | Chia việc đếm thành những mảnh nhỏ |
| Phân phối nhị thức | Sáu dải, dải nào cũng có bốn cách | Đếm số lần thành công khi số phép thử định trước |
| Trung bình $np$ | 600 vương miện trong 1000 tháng | Biết tính đều ra thì được bao nhiêu |
| Thừa số của một bước | Cầu thang có thể lên trước, rồi chỉ đi xuống | Biết số nào dễ gặp nhất |
| Độ lệch chuẩn | Số vương miện lệch nhiều hơn, tỉ lệ lệch ít hơn | Biết một số đếm thường cách trung bình bao xa |

## Thử nghĩ xem

1. Với chén trà, xác suất để trong bốn buổi sáng có ít nhất một vương miện là bao nhiêu? Trung bình có mấy vương miện?
2. Phố bên cạnh có 25 lá thăm. Trong 30 buổi sáng, phố ấy trung bình có mấy vương miện, và xác suất để cả tháng không có chiếc nào là bao nhiêu?
3. Một hộp có 100 vé, trong đó 20 vé trúng thưởng. Một người lấy ra năm vé cùng một lúc. Số vé trúng trong năm vé ấy có phân phối nhị thức không?

::: {.answers}
**Lời giải.** 1. Trong 81 cách có 16 cách không có vương miện nào, nên xác suất là $\frac{65}{81}\approx0{,}80$. Trung bình là $4\cdot\frac13=\frac43$, mà không xác suất nào lớn được như vậy. 2. Lúc này $p=\frac{25}{500}=\frac1{20}$. Trung bình là $30\cdot\frac1{20}=1{,}5$, và xác suất để cả tháng không có chiếc nào là $(\frac{19}{20})^{30}\approx0{,}215$. 3. Không. Năm vé được lấy ra cùng lúc và không vé nào được trả lại, nên mỗi vé làm thay đổi chiếc hộp đối với những vé kia. Trung bình vẫn là $5\cdot\frac{20}{100}=1$. Truyện 5.3 kể về cách rút như thế.
:::

## Ghi chú lịch sử

**Newton và những con xúc xắc của ông Pepys.** Tháng 11 năm 1693, Samuel Pepys hỏi Isaac Newton về một vụ cược. Điều nào dễ xảy ra nhất: ít nhất một mặt sáu khi gieo 6 xúc xắc, ít nhất hai khi gieo 12, hay ít nhất ba khi gieo 18? Số mặt sáu trung bình vừa đúng là 1, 2 và 3. Pepys tin vào cách thứ ba. Newton tính ra khoảng $0{,}665$ cho cách thứ nhất, $0{,}619$ cho cách thứ hai, và nói rằng cách thứ ba còn kém hơn nữa. Giá trị ấy là khoảng $0{,}597$. Nhà sử học Stephen Stigler đã chỉ ra rằng Newton đếm đúng, còn lý do ngắn gọn mà ông viết kèm theo thì không đứng vững.

*Nguồn: S. M. Stigler, "Isaac Newton as a Probabilist", Statistical Science 21 (2006), 400 đến 403.*

**Cuốn sách ra muộn tám năm.** Phép thử có hai kết quả mang tên Jacob Bernoulli, người thành Basel. Cuốn sách của ông về xác suất, *Ars Conjectandi*, nghĩa là "Nghệ thuật phỏng đoán", được in năm 1713, tám năm sau khi ông mất. Lúc ông qua đời, sách vẫn chưa viết xong. Trong sách có nhiều trò chơi, kèm câu hỏi người chơi nên trông đợi được bao nhiêu. Sách cũng hỏi xác suất thật ra là gì, và một câu trả lời trong sách coi đó là mức độ chắc chắn, có thể đo được.

*Nguồn: MacTutor History of Mathematics Archive, "Jacob (Jacques) Bernoulli".*
