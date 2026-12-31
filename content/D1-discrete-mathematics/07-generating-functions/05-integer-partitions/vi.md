---
title: Chỉ đồng số lẻ, hay không đồng nào lặp
form: 2
quote: "Tôi trả bằng một đồng xu còn ấm, và ông ta hỏi trước kia nó là đồng gì."
by: "Trích nhật ký của một bà khách giặt đồ"
---

Trên nắp hộp tiền dán hai mảnh giấy, mỗi mảnh nói một đằng.

Mảnh thứ nhất ghi: "Chỉ trả bằng đồng số lẻ." Đó là chữ của ông nội bà thợ giặt. Mảnh thứ hai ghi: "Không bao giờ trả hai đồng giống nhau." Đó là chữ của bà nội. Bà thợ giặt kính trọng cả hai người. Ngày trả công này bà theo mảnh giấy thứ nhất, ngày trả công sau bà theo mảnh thứ hai.

Xưởng đúc tiền của thị trấn đúc đủ mọi loại đồng xu có giá trị là số nguyên: đồng $1$ xu, $2$ xu, $3$ xu, $4$ xu và cứ thế tiếp. Đồng $1$, $3$, $5$ là đồng số lẻ, đồng $2$, $4$, $6$ là đồng số chẵn. Thứ Năm hôm ấy, người làm xà phòng mang tới một hóa đơn $6$ xu, và Alice với Oliver được sai đi lấy tiền.

Oliver mừng vì hôm nay đến lượt bà nội. Bà nội cho dùng cả đồng số chẵn nữa kia mà, cậu nói, vậy theo bà nội thì phải có nhiều cách trả hơn. Alice thì nghĩ đến ông nội, người cho phép trả bao nhiêu đồng giống nhau cũng được. Mảnh giấy nào để lại nhiều cách trả một hóa đơn hơn?

## Mọi cách trả tiền

Trước hết phải nói thế nào là một cách trả. Ta chỉ xét có những đồng xu nào, không xét chúng nằm trên bàn theo thứ tự nào. Một đồng $5$ với một đồng $1$ hay một đồng $1$ với một đồng $5$ đều là một cách. Nếu không theo mảnh giấy nào thì có mười một cách trả $6$ xu.

![Hình 1. Mười một cách trả 6 xu, đồng lớn nhất đứng trước.](figs/01-vi.svg)

Viết một số nguyên thành tổng của các số nguyên dương mà không kể thứ tự thì gọi là một **phân hoạch** của số ấy. Ta gặp phân hoạch ở mọi nơi mà một thứ được chia thành nhiều phần và chỉ độ lớn của các phần là đáng kể. Ở đây mỗi phân hoạch là một cách trả tiền, và các số hạng của tổng là những đồng xu. Số phân hoạch của $n$ viết là $p(n)$. Vậy $p(6)=11$.

Làm sao biết là không sót cách nào? Ta treo cho mỗi loại xu một sợi dây. Chỉ với đồng $1$ thì hóa đơn nào cũng trả được theo đúng một cách, nên dây của đồng $1$ là dây toàn số một. Chỉ với đồng $2$ thì trả được $0,2,4,6,\dots$ xu, mỗi số tiền một cách. Đồng $k$ đứng một mình trả được $0,k,2k,3k,\dots$, và dây của nó là

$$1+x^k+x^{2k}+x^{3k}+\cdots=\frac1{1-x^k}.$$

Trả bằng đồng $1$ và đồng $2$ nghĩa là có một nắm đồng $1$ và một nắm đồng $2$, giá trị hai nắm cộng lại. Vậy hai dây được nhân với nhau, như hôm thứ Hai. Ở kẹp số $6$ của tích có số $4$. Tiền trả có thể gồm $0$, $1$, $2$ hoặc $3$ đồng $2$, phần còn lại trả bằng đồng $1$.

![Hình 2. Dây của đồng 1, dây của đồng 2, và tích của chúng: số cách trả bằng đồng 1 và đồng 2.](figs/02-vi.svg)

Thêm mỗi loại xu là thêm một thừa số. Việc này làm được trong một bảng, và mỗi tấm thẻ chỉ tốn một phép cộng. Lấy đồng $3$ và hóa đơn $6$ xu làm ví dụ. Có thể trong tiền trả không có đồng $3$ nào. Khi ấy cách trả này đã nằm ở dòng trên, và ở đó có $4$ cách. Hoặc có đồng $3$. Khi ấy bớt đi một đồng $3$, ta còn một cách trả $3$ xu bằng các đồng $1$, $2$, $3$, và những cách này nằm ở cùng dòng, lùi về trái ba kẹp. Có $3$ cách. Cộng lại được $4+3=7$.

| Các đồng xu | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 1, 2 | 1 | 1 | 2 | 2 | 3 | 3 | 4 |
| 1, 2, 3 | 1 | 1 | 2 | 3 | 4 | 5 | 7 |
| 1 đến 4 | 1 | 1 | 2 | 3 | 5 | 6 | 9 |
| 1 đến 5 | 1 | 1 | 2 | 3 | 5 | 7 | 10 |
| 1 đến 6 | 1 | 1 | 2 | 3 | 5 | 7 | 11 |

Số nguyên dương nào cũng có một đồng xu, nên có vô số thừa số. Nhân sao cho hết? Đồng $7$ quá lớn đối với hóa đơn $6$ xu, và dây của nó bắt đầu bằng $1+x^7$. Nó chẳng thay đổi gì ở các kẹp đứng trước kẹp số $7$. Vậy mỗi kẹp chỉ thay đổi trong mấy lần nhân đầu, rồi thẻ của nó đứng yên. Những tấm thẻ đã đứng yên ấy làm thành dây của mọi cách trả, và ta viết dây ấy là

$$\frac1{(1-x)(1-x^2)(1-x^3)(1-x^4)\cdots}.$$

Một chương trình nhỏ điền bảng đến $100$ xu chỉ trong chớp mắt, và nó cho $p(100)=190\,569\,292$.

## Một khay khuy áo

Người làm xà phòng không muốn nhận quá hai đồng xu, vì một bên túi của ông bị thủng. Có bao nhiêu cách trả $6$ xu bằng nhiều nhất hai đồng?

Bà thợ giặt lấy một cái khay. Với mỗi đồng xu, bà xếp một hàng ngang khuy áo, đồng ấy đáng giá bao nhiêu xu thì hàng có bấy nhiêu khuy, hàng dài nhất ở trên cùng. Rồi bà bước sang cạnh kia của khay và đọc theo cột. Bây giờ mỗi cột là một đồng xu. Khuy áo vẫn là ngần ấy khuy, nên tổng vẫn thế. Nếu trước đó có nhiều nhất hai hàng thì bây giờ mỗi cột có nhiều nhất hai khuy, tức là chỉ còn đồng $1$ và đồng $2$.

Đi theo chiều ngược lại cũng được. Xếp một cách trả gồm đồng $1$ và đồng $2$ lên khay rồi đọc theo cột, ta có nhiều nhất hai đồng xu. Và ai đọc theo cột hai lần liền thì gặp lại cách trả ban đầu. Vậy mỗi cách trả ở bên này ghép với đúng một cách trả ở bên kia. Số cách trả chỉ dùng đồng $1$ và đồng $2$ đã có trong bảng: $4$ cách.

![Hình 3. Hàng trên: các cách trả bằng nhiều nhất hai đồng. Hàng dưới: vẫn các khay ấy, đọc theo cột. Bây giờ không đồng nào lớn hơn 2.](figs/03-vi.svg)

## Hai mảnh giấy

Giờ thì quay lại hai mảnh giấy. Theo mảnh của ông nội, ta chỉ nhân các dây của đồng $1,3,5,7,\dots$ Theo mảnh của bà nội, mỗi đồng $k$ chỉ có mặt một lần hoặc không có mặt. Dây của nó là $1+x^k$, và ta nhân tất cả các dây như thế. Alice chép ra các cách trả $6$ xu theo từng mảnh giấy.

![Hình 4. Các cách trả 6 xu theo hai mảnh giấy.](figs/04-vi.svg)

Bốn với bốn. Cô đếm thêm cho những hóa đơn nhỏ khác.

| Hóa đơn (xu) | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Chỉ đồng số lẻ | 1 | 1 | 2 | 2 | 3 | 4 | 5 | 6 |
| Không đồng nào lặp | 1 | 1 | 2 | 2 | 3 | 4 | 5 | 6 |

Oliver ngờ rằng hai ông bà đã bàn trước với nhau. Nhưng từ hôm thứ Tư, cậu không còn coi tám tấm thẻ là một lý do nữa. Có phải hóa đơn nào cũng vậy không?

Hãy nhìn một ngoặc. $(1+x^k)(1-x^k)=1-x^{2k}$, vì hai số hạng ở giữa triệt tiêu nhau. Vậy

$$1+x^k=\frac{1-x^{2k}}{1-x^k}.$$

Viết điều này cho các đồng từ $1$ đến $6$ rồi nhân lại. Trên tử có các ngoặc với $2,4,6,8,10,12$. Dưới mẫu có các ngoặc với $1,2,3,4,5,6$. Những ngoặc với $2$, $4$ và $6$ có cả ở trên lẫn ở dưới, nên gạch đi được:

$$(1+x)(1+x^2)\cdots(1+x^6)=\frac{(1-x^8)(1-x^{10})(1-x^{12})}{(1-x)(1-x^3)(1-x^5)}.$$

![Hình 5. Các ngoặc có dấu nhân đỏ xuất hiện cả ở trên lẫn ở dưới nên gạch đi được. Dưới mẫu chỉ còn số lẻ.](figs/05-vi.svg)

Lấy $1$ chia cho mẫu thì được dây của ông nội với các đồng $1,3,5$. Phần tử là $1$ rồi không có gì cho đến kẹp số $8$, nên nhân với nó không làm thay đổi tấm thẻ nào trước kẹp số $8$. Hóa đơn không quá $6$ xu thì không cần đồng nào lớn hơn $6$. Vậy với mọi hóa đơn ấy, hai mảnh giấy cho cùng một số cách trả.

Với hóa đơn $n$ lớn hơn, ta lấy các đồng từ $1$ đến $n$ thay cho từ $1$ đến $6$. Ngoặc chẵn nào ở dưới thì cũng có ở trên, và ta gạch cả hai. Thế là mọi số chẵn đến $n$ đã dùng hết. Vì vậy ngoặc nào còn lại ở trên thì lũy thừa của $x$ trong đó lớn hơn $n$, và nó không làm thay đổi gì ở các kẹp từ $0$ đến $n$. Vậy **với mỗi hóa đơn, hai mảnh giấy cho cùng một số cách trả**.

## Cái lò nhỏ

Người làm xà phòng chưa chịu. Ông thấy rõ là mỗi bên có bốn cách, nhưng cách nào ứng với cách nào? Mấy ngoặc không nói gì về chuyện ấy.

Bà thợ giặt mở cái lò mà bà vẫn dùng để nung bàn là. Có hai đồng xu giống nhau nằm cạnh nhau, bà bảo, thì đem nấu chảy thành một. Hai đồng $3$ thành một đồng $6$, còn hai đồng $6$ thì sẽ thành một đồng $12$. Giá trị vẫn giữ nguyên, số đồng xu thì ít đi, nên việc này phải có lúc dừng. Nó dừng khi không còn hai đồng nào giống nhau, và khi ấy bà nội hài lòng.

Bà làm thử với $15$ xu toàn đồng số lẻ: $5+3+3+1+1+1+1$. Hai đồng $3$ thành đồng $6$. Bốn đồng $1$ thành hai đồng $2$, rồi hai đồng $2$ thành đồng $4$. Đồng $5$ chỉ có một mình nên vẫn nguội. Cuối cùng trên đĩa còn $6+5+4$.

![Hình 6. Các đồng giống nhau nấu chảy từng đôi cho đến khi không còn đồng nào trùng nhau. Đồng ra từ lò có màu cam. Cưa đôi chúng mãi thì lại được toàn số lẻ.](figs/06-vi.svg)

Đường về dùng cưa. Cưa đôi mỗi đồng số chẵn, rồi cưa tiếp cho đến khi miếng nào cũng lẻ. Đồng $6$ cho hai đồng $3$, đồng $4$ cho bốn đồng $1$, và ta lại có số tiền lúc đầu. Đây không phải là may mắn. Đồng $1$ chỉ có thể thành đồng $1,2,4,8$ và cứ thế tiếp, đồng $3$ chỉ có thể thành đồng $3,6,12$. Không có gì lẫn vào nhau. Kết cục của các đồng $1$ cũng chắc chắn, dù lúc đầu ta chọn cặp nào. Nếu số đồng $1$ là lẻ thì còn thừa đúng một đồng, nếu chẵn thì không thừa đồng nào. Sau đó với các đồng $2$ cũng thế, và cứ thế tiếp. Vậy cưa và nấu chảy là hai việc ngược nhau, và mỗi cách trả của ông nội ghép với đúng một cách trả của bà nội.

::: {.verse}
**Cái lò nhỏ**

| Hai đồng ba, bỏ chung lò,
| Chảy ra đồng sáu, vừa to vừa hồng.
| Bốn đồng một chảy hai vòng,
| Được hai đồng bé, rồi chồng thành to.
| Đồng năm lẻ bạn nằm co,
| Không ai chung cặp, khỏi lò, khỏi đau.
| Sáu, năm, bốn, trước như sau
| Vẫn mười lăm, chẳng trùng nhau đồng nào.
:::

## Con đường đã đi

![Hình 7. Từ một đồng xu đến hai mảnh giấy.](figs/07-vi.svg)

Người làm xà phòng nhận $6$ xu bằng một đồng duy nhất, và ông thổi cho nguội rồi mới bỏ vào bên túi lành. Oliver viết mảnh giấy thứ ba, đặt lên trên hai mảnh kia:

::: {.verse}
**Hai mảnh giấy**

| Giấy này: toàn số lẻ,
| Bao nhiêu đồng cũng xong.
| Giấy kia: số tùy ý,
| Nhưng mỗi số một đồng.
|
| Hai lời nghe khác hẳn,
| Số cách vẫn bằng nhau.
| Trên dưới cùng gạch bớt,
| Mẫu chẵn có còn đâu.
|
| Muốn biết cách nào ghép
| Với cách nào, hỏi lò:
| Hai đồng nào giống hệt
| Thì chảy thành đồng to.
:::

Hai đồng xu giống nhau đổi chỗ cho nhau thì chẳng ai hay. Nhưng thứ Sáu, thủy thủ đoàn của chiếc phà sẽ mang áo đến giặt, và chiếc nào cũng có một cái tên khâu trong cổ áo. Sợi dây sẽ ra sao khi trên đó không có hai món nào giống nhau?

## Bí mật toán học

> **Phân hoạch của số nguyên:** một cách viết $n$ thành tổng các số nguyên dương, không kể thứ tự. $p(n)$ là số phân hoạch của $n$, và $p(0)=1$. Các số đầu tiên là $1,1,2,3,5,7,11,15,22,30,42$.
>
> **Công thức tích của Euler:** $\displaystyle\sum_{n\ge0}p(n)\,x^n=\frac1{(1-x)(1-x^2)(1-x^3)\cdots}$. Thừa số $\dfrac1{1-x^k}$ ứng với các phần bằng $k$. Thẻ ở kẹp số $n$ không thay đổi nữa sau thừa số có $k=n$.
>
> **Các phần khác nhau:** nếu mỗi phần chỉ được có mặt nhiều nhất một lần thì thừa số cho $k$ là $1+x^k$.
>
> **Lẻ và khác nhau:** với mỗi $n$, số phân hoạch của $n$ thành các phần lẻ bằng số phân hoạch của $n$ thành các phần khác nhau.
>
> **Hàng và cột:** với mỗi $n$ và $m$, số phân hoạch của $n$ có nhiều nhất $m$ phần bằng số phân hoạch của $n$ có mọi phần không quá $m$.

Các phần chính là những đồng xu trong truyện. Muốn đọc một thừa số, hãy mở nó ra thành một sợi dây: $\frac1{1-x^3}=1+x^3+x^6+\cdots$ nghĩa là "không có đồng $3$, một đồng $3$, hai đồng $3$, và cứ thế tiếp".

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phân hoạch của $n$ | Một cách trả tiền, không kể thứ tự | Nói rõ ta đếm cái gì |
| $\frac1{1-x^k}$ | Bao nhiêu đồng $k$ cũng được | Dựng dây dần dần, từng loại xu |
| Bảng | Thẻ ở trên cộng thẻ lùi về trái $k$ kẹp | Tính $p(n)$ thật nhanh |
| Tích vô hạn | Đồng $7$ quá lớn cho hóa đơn $6$ xu | Biết vì sao không có gì hỏng |
| $1+x^k=\frac{1-x^{2k}}{1-x^k}$ | Gạch ngoặc ở trên và ở dưới | Chỉ ra hai số đếm bằng nhau |
| Nấu chảy và cưa | Cái lò nhỏ | Chỉ ra ai ghép với ai |
| Khay khuy áo | Hàng đọc thành cột | Đổi số đồng xu thành đồng lớn nhất |

## Thử nghĩ xem

1. Hãy viết ra năm cách trả $7$ xu chỉ bằng đồng số lẻ và năm cách không có đồng nào lặp.
2. Bỏ $3+3+3+1+1$ vào lò thì ra những đồng nào, và cưa $12+5$ thì được những đồng nào?
3. Một nước chỉ có đồng $1$, $5$ và $10$. Dây của các cách trả ở nước ấy có những thừa số nào, và ở đó có bao nhiêu cách trả $10$ xu?

::: {.answers}
**Lời giải.** 1. Đồng số lẻ: $7$, $5+1+1$, $3+3+1$, $3+1+1+1+1$ và bảy đồng $1$. Không đồng nào lặp: $7$, $6+1$, $5+2$, $4+3$, $4+2+1$. 2. Hai đồng $3$ thành đồng $6$, còn thừa một đồng $3$, hai đồng $1$ thành đồng $2$: $6+3+2$. Cưa đồng $12$ thì được bốn đồng $3$, đồng $5$ giữ nguyên: $5+3+3+3+3$. 3. Dây ấy là $\frac1{(1-x)(1-x^5)(1-x^{10})}$. Trả $10$ xu có bốn cách: $10$, $5+5$, một đồng $5$ với năm đồng $1$, và mười đồng $1$.
:::

## Ghi chú lịch sử

**Euler và những phần không bằng nhau.** Trong cuốn *Nhập môn giải tích các đại lượng vô hạn*, Leonhard Euler dành riêng một chương cho việc phân hoạch các số. Ở đó ông nhân các ngoặc $1+x$, $1+x^2$, $1+x^3$ và cứ thế tiếp, rồi chỉ ra rằng mỗi số có bao nhiêu phân hoạch thành các phần khác nhau thì có bấy nhiêu phân hoạch thành các phần lẻ. Cũng trong chương ấy, ông hỏi một người buôn cần những quả cân nào. Chỉ cần mỗi loại $1$, $2$, $4$, $8$ và cứ thế tiếp một quả là cân được mọi số nguyên, và mỗi số chỉ có một cách.

**Một cái bảng dài.** Percy MacMahon công bố số phân hoạch của $200$ số nguyên đầu tiên. Cái bảng ấy có người dùng thật. Srinivasa Ramanujan nhìn các con số trong bảng rồi đoán ra những tính chất mới của $p(n)$, và ông chứng minh được một số trong đó. Cùng với Godfrey Hardy, ông còn tìm ra một công thức cho giá trị gần đúng của $p(n)$.

*Nguồn: L. Euler, "Introductio in analysin infinitorum", tập 1, Chương 16, bản dịch tiếng Anh của Ian Bruce. J. J. O'Connor và E. F. Robertson, "Percy Alexander MacMahon" và "Srinivasa Aiyangar Ramanujan", MacTutor History of Mathematics.*
