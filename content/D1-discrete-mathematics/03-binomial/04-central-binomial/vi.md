---
title: Viên đá lớn nhất ở giữa
form: 2
quote: "Đồng xu của tôi công bằng lắm. Tôi hỏi mười lần, sáu lần nó gật, bốn lần nó lắc."
by: "Chủ một đồng xu"
---

Oliver đặt bữa trưa của mình vào số năm mươi. Cậu dám cược rằng với một trăm tay chèo thì phần lớn các đội có thể lập được gồm đúng năm mươi người. Bà trông bậc thang nhận lời. Chẳng ai gọi nổi từng ấy đội ra bến, nên bà dốc hết túi tiền xu lên bàn bếp.

"Mỗi đồng xu là một tay chèo," bà nói. "Ngửa thì đi, sấp thì ở lại."

Đổi như vậy là công bằng. Đồng xu tung lên sẽ rơi xuống một trong hai mặt, và hai mặt có khả năng như nhau. Một dãy kết quả của một trăm lần tung khi ấy chính là một đội lấy từ một trăm tay chèo, và mọi dãy đều có khả năng như nhau. Vậy câu hỏi bây giờ là: xác suất để có đúng một nửa mặt ngửa là bao nhiêu?

## Mười đồng xu

Hai bạn bắt đầu với mười đồng xu và hai mươi lượt tung. Sau mỗi lượt, một người đếm số mặt ngửa.

![Hình 1. Hai mươi lượt tung mười đồng xu. Mỗi chấm là một lượt. Năm mặt ngửa xuất hiện năm lần.](figs/01-vi.svg)

Trong hai mươi lượt có năm lượt ra đúng năm mặt ngửa, chưa được đến một nửa. "Xui quá," Oliver nói. Nhưng ở đây thì vận may tính được. Nếu phân biệt được các đồng xu với nhau thì mười đồng rơi theo $2\cdot2\cdots2=2^{10}=1024$ cách. Số cách ra năm mặt ngửa là số đội năm người chọn từ mười tay chèo, và viên đá ấy nằm ở chính giữa bậc $10$, tại vị trí $5$:

$$\binom{10}5=252,\qquad \frac{252}{1024}\approx0{,}246.$$

Vậy cứ khoảng bốn lượt thì có một lượt được đúng nửa ngửa nửa sấp, và năm lần trong hai mươi lượt là vừa đúng mức mong đợi. Số $\binom{2n}n$ nằm giữa một bậc chẵn gọi là **hệ số nhị thức trung tâm**. Oliver đúng ở một điểm: đó là số lớn nhất của bậc. Nhưng lớn nhất là một chuyện, còn chiếm phần lớn lại là chuyện khác.

![Hình 2. Bậc 10 vẽ thành một hàng cột. Cột giữa cao nhất, thế mà ba phần tư số trường hợp vẫn nằm ở hai bên.](figs/02-vi.svg)

## Vì sao ở giữa là lớn nhất

Nhìn hình vẽ của bậc $10$ thì thấy ngay. Nhưng hình của một bậc chẳng nói gì về bậc sau, nên Alice muốn có lý do.

Hãy đi dọc bậc này từ trái sang phải và ở mỗi viên đá hỏi xem viên kế tiếp sinh ra từ nó như thế nào. Ở vị trí $4$ là số $210$, số đội bốn người. Mỗi đội ấy có thể nhận thêm một người trong $6$ người còn trên bến. Vậy có $210\cdot6=1260$ cặp gồm một đội và một người mới. Mỗi đội năm người xuất hiện ở đó mấy lần? Ai trong $5$ người cũng có thể là người đến sau cùng, nên đội ấy xuất hiện $5$ lần. Và đúng là $1260:5=252$. Từ $210$ sang $252$, ta nhân với $\frac65$.

Ở vị trí nào cũng đếm được như thế. Tử số là số người còn trên bến, mẫu số là số người của đội mới.

| Từ vị trí | Sang vị trí | Thừa số | Con số |
|---|---|---|---|
| $0$ | $1$ | $\frac{10}1$ | $1\to10$ |
| $1$ | $2$ | $\frac92$ | $10\to45$ |
| $2$ | $3$ | $\frac83$ | $45\to120$ |
| $3$ | $4$ | $\frac74$ | $120\to210$ |
| $4$ | $5$ | $\frac65$ | $210\to252$ |
| $5$ | $6$ | $\frac56$ | $252\to210$ |

Tử số giảm, mẫu số tăng, nên qua mỗi vị trí thừa số lại nhỏ đi. Chừng nào số người còn trên bến nhiều hơn số người của đội mới thì thừa số lớn hơn $1$ và các viên đá lớn lên. Sau đó thừa số nhỏ hơn $1$ và cứ nhỏ hơn $1$ mãi, nên các viên đá bé dần. Việc đổi chiều chỉ xảy ra một lần, và xảy ra ở chính giữa.

![Hình 3. Từ viên đá này sang viên đá kế tiếp ở bậc 10. Đến giữa bậc thì thừa số nào cũng lớn hơn 1, qua giữa bậc thì thừa số nào cũng nhỏ hơn 1.](figs/03-vi.svg)

Bậc lẻ không có viên nào nằm ở chính giữa. Ở bậc $9$, thừa số từ vị trí $4$ sang vị trí $5$ là $\frac55=1$. Vì vậy hai viên đá cùng đứng đầu, $126$ và $126$.

::: {.verse}
**Năm mươi**

| Trăm đồng xu, đoán năm mươi,
| Không đâu đoán khéo bằng người ngồi đây.
| Viên cao nhất ở giữa này,
| Số cao thì đúng, đĩa nay trống rồi.
| Đoán hay đến mấy, than ôi,
| Vẫn thua gần hết, bà ngồi nhắc cho.
:::

## Thêm hai đồng xu

Thế còn một trăm đồng? Alice không muốn nhân những số có ba mươi chữ số. Cô chỉ hỏi xem thêm hai đồng xu thì xác suất thay đổi ra sao.

Với bốn lần tung, có $\binom42=6$ dãy nửa ngửa nửa sấp, và $6:16=0{,}375$. Với sáu lần tung có $\binom63=20$ dãy, và $20:64\approx0{,}313$. Số tất cả các dãy đã tăng gấp bốn. Viên đá ở giữa thì không theo kịp hẳn:

$$\frac{20}{64}=\frac6{16}\cdot\frac56.$$

Số $\frac56$ ở đâu ra? Công thức của chương 2 cho $\binom42=\frac{4\cdot3\cdot2\cdot1}{(2\cdot1)(2\cdot1)}$. Sang $\binom63$ thì trên tử có thêm hai thừa số $6\cdot5$, dưới mẫu có thêm hai thừa số $3\cdot3$. Tính cả việc số tất cả các dãy tăng gấp $4$, ta được $\frac{6\cdot5}{3\cdot3\cdot4}$, tức là $\frac56$. Với hai đồng xu tiếp theo thì được $\frac{8\cdot7}{4\cdot4\cdot4}=\frac78$, và cứ thế. Vậy xác suất nửa ngửa nửa sấp viết được thành một tích, chẳng hạn với mười lần tung:

$$\frac12\cdot\frac34\cdot\frac56\cdot\frac78\cdot\frac9{10}=\frac{252}{1024}.$$

Thừa số nào cũng nhỏ hơn $1$, nên cứ thêm hai đồng xu là xác suất giảm. Nhưng các thừa số càng lúc càng gần $1$. Biết đâu xác suất sẽ dừng lại ở một mức nào đó, chẳng hạn một phần năm?

Bà cụ viết một tích thứ hai bên dưới tích thứ nhất, với những phân số xen vào giữa các phân số ở trên.

$$\frac23\cdot\frac45\cdot\frac67\cdot\frac89\cdot\frac{10}{11}$$

Mỗi phân số ở dưới lớn hơn một chút so với phân số ở ngay trên: $\frac23$ lớn hơn $\frac12$, $\frac45$ lớn hơn $\frac34$. Vậy tích thứ hai lớn hơn tích thứ nhất. Nhưng hãy nhân hai tích với nhau. Khi ấy số $2$ khử số $2$, số $3$ khử số $3$, cứ thế đến số $10$. Chỉ còn lại $\frac1{11}$.

![Hình 4. Hai tích xen kẽ vào nhau. Chỉ còn lại số 1 ở đầu và số 11 ở cuối.](figs/04-vi.svg)

Vậy tích thứ nhất nhân với chính nó thì nhỏ hơn $\frac1{11}$. Với một trăm lần tung, cũng phép tính ấy kết thúc ở $\frac1{101}$. Số nào có bình phương nhỏ hơn $\frac1{101}$ thì nhỏ hơn $0{,}1$, vì $0{,}1\cdot0{,}1=\frac1{100}$, mà số này đã lớn hơn $\frac1{101}$. Với một triệu lần tung, bình phương nhỏ hơn một phần triệu, nên xác suất nhỏ hơn một phần nghìn. Dù đặt mức nào, rồi xác suất cũng xuống thấp hơn.

| Số lần tung | Viên đá ở giữa | Tất cả các dãy | Xác suất nửa ngửa nửa sấp |
|---|---|---|---|
| $2$ | $2$ | $4$ | $0{,}5$ |
| $4$ | $6$ | $16$ | $0{,}375$ |
| $10$ | $252$ | $1024$ | $0{,}246$ |
| $20$ | $184\,756$ | $1\,048\,576$ | $0{,}176$ |
| $100$ | một số có $30$ chữ số | một số có $31$ chữ số | $0{,}080$ |

Dòng cuối do máy tính ra. Đúng năm mươi mặt ngửa trong một trăm lần tung chỉ xảy ra trong khoảng tám trường hợp trên một trăm, chưa được một phần mười hai.

## Vậy những trường hợp kia ở đâu?

Oliver mất bữa trưa nhưng vẫn chưa hiểu. Tối hôm trước, bên tấm bảng đen, hai bạn đã biết rằng gần như mọi đội lấy từ một trăm tay chèo đều có từ bốn mươi đến sáu mươi người. Sao bây giờ chỉ có tám phần trăm số đội có đúng năm mươi người?

Cả hai điều đều đúng. Từ $40$ đến $60$ có $21$ số, và chúng chia nhau các trường hợp. Bốn mươi chín mặt ngửa có xác suất $0{,}078$, gần bằng năm mươi. Từ $45$ đến $55$ mặt ngửa có mười một viên đá, và gộp lại chúng chiếm khoảng $73$ trường hợp trên một trăm.

![Hình 5. Một trăm lần tung. Cột cam là đúng năm mươi, còn các cột từ 45 đến 55 chiếm khoảng 73 trong 100 trường hợp.](figs/05-vi.svg)

Cũng có thể nói viên đá ở giữa lớn chừng nào mà không cần tích. Ở bậc $2n$, số ấy vào khoảng $4^n$ chia cho căn bậc hai của $\pi n$, trong đó $\pi$ là số pi của đường tròn. Với một trăm lần tung, cách này cho $0{,}0798$ thay vì $0{,}0796$. Đường tròn làm gì giữa đám tiền xu thì ở đây ta tạm tin. Chương 12 của tập N1 sẽ chỉ ra.

## Con đường đã đi

![Hình 6. Con số đoán tốt nhất, và giá trị của nó.](figs/06-vi.svg)

Bà cụ ăn nửa bữa trưa rồi trả lại nửa kia, vì cậu vốn muốn một nửa mà. Năm mươi vẫn là con số đoán tốt nhất. Ai phải đoán đúng một số thì nên đoán số ấy, nhưng đừng đem bữa trưa ra đặt.

Nhưng Oliver đã ghi lại một lượt tung, từng đồng một theo thứ tự, và bây giờ cậu nhìn vào thứ tự ấy. Có sáu ngửa và bốn sấp, và ngửa dẫn trước từ đồng đầu tiên cho đến đồng cuối cùng. Khi một bên thắng sáu bốn thì chuyện thường diễn ra như thế ư?

## Bí mật toán học

> **Định nghĩa.** **Hệ số nhị thức trung tâm** là $\binom{2n}n$, số nằm chính giữa bậc $2n$.
>
> **Số lớn nhất của một bậc.** Với $0\le k<n$ ta có
>
> $$\binom n{k+1}=\binom nk\cdot\frac{n-k}{k+1}.$$
>
> Thừa số này lớn hơn $1$ chừng nào $k+1<n-k$, và nhỏ hơn $1$ kể từ khi $k+1>n-k$. Vậy các số của một bậc tăng cho đến giữa rồi giảm. Nếu $n$ chẵn thì số duy nhất ở chính giữa là số lớn nhất. Nếu $n$ lẻ thì hai số ở giữa bằng nhau và cùng lớn nhất.
>
> **Nửa ngửa nửa sấp.** Tung một đồng xu công bằng $2n$ lần, với $n\ge1$, thì xác suất để có đúng $n$ mặt ngửa là
>
> $$p_n=\frac{\binom{2n}n}{4^n}=\frac12\cdot\frac34\cdot\frac56\cdots\frac{2n-1}{2n}.$$
>
> **Giảm nhanh đến đâu.** Với $n\ge1$ ta có
>
> $$\frac1{4n}\le p_n^2<\frac1{2n+1}.$$
>
> Nửa bên phải là phép tính với tích thứ hai. Nửa bên trái suy ra từ một tích thứ ba, $\frac12\cdot\frac23\cdot\frac45\cdots\frac{2n-2}{2n-1}$. Tích này không lớn hơn $p_n$, và nhân với $p_n$ thì được $\frac1{4n}$. Với $n=50$, hai cái chặn này cho biết xác suất nằm giữa $0{,}0707$ và $0{,}0996$. Mọi xác suất ở đây đều là phân số trên những dãy có khả năng như nhau: tử số là số dãy thuận lợi, mẫu số là số tất cả các dãy.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Thừa số từ viên này sang viên kế tiếp | Đội chèo nhận thêm một người | Tính viên kế tiếp mà không cần các bậc phía trên |
| Viên đá lớn nhất | Thừa số xuống dưới $1$ chỉ một lần | Tìm con số nên đoán |
| Hệ số nhị thức trung tâm | Cột cao nhất | Đếm các dãy nửa ngửa nửa sấp |
| Tích cho xác suất | Thêm hai đồng xu | Cho thấy xác suất giảm |
| Tích thứ hai | Các phân số xen kẽ vào nhau | Cho thấy xác suất xuống thấp hơn mọi mức |

## Thử nghĩ xem

1. Trong một gia đình có bốn người con, hai gái hai trai có dễ xảy ra hơn ba người cùng giới và một người khác giới không? Coi như gái và trai có khả năng như nhau.
2. Ở bậc $20$, số chính giữa là $184\,756=4\cdot11\cdot13\cdot17\cdot19$. Vì sao mọi số nguyên tố giữa $10$ và $20$ đều phải có mặt trong đó?
3. Vì sao số lớn nhất trong mười một số ở bậc $10$ ít nhất cũng bằng $1024:11$, dù ta chẳng biết gì về bậc ấy ngoài tổng của nó?

::: {.answers}
**Lời giải.** 1. Không. Có $16$ dãy có khả năng như nhau. Hai gái hai trai chiếm $6$ dãy. Ba gái một trai chiếm $4$ dãy, ba trai một gái cũng $4$ dãy, cộng lại là $8$. Viên đá ở giữa là lớn nhất, nhưng ở đây nó phải đọ với hai viên khác gộp lại. 2. Dùng công thức của chương 2: tử số là $20\cdot19\cdots11$, mẫu số là $10\cdot9\cdots1$. Các số nguyên tố $11$, $13$, $17$ và $19$ nằm trên tử. Dưới mẫu chỉ có các số đến $10$, không số nào khử được những số nguyên tố ấy. Vì thế chúng ở lại trong kết quả. 3. Nếu cả mười một số đều nhỏ hơn $1024:11$ thì tổng của chúng nhỏ hơn $1024$. Vậy ít nhất một số phải bằng hoặc lớn hơn trung bình cộng, vào khoảng $93$. Con số thật là $252$.
:::

## Ghi chú lịch sử

**Một tập sách mỏng bằng tiếng Latinh.** Abraham de Moivre hỏi các số ở giữa một bậc sẽ ra sao khi bậc ấy nằm sâu tít phía dưới. Ông in câu trả lời thành một tập sách mỏng, đề ngày 13 tháng 11 năm 1733. Trong đó có đường cong mà ngày nay người ta gọi là đường cong hình chuông. Có một hằng số lúc đầu ông chỉ tính được giá trị bằng số. James Stirling phát hiện ra trong hằng số ấy có một đường tròn ẩn mình, đó là căn bậc hai của $2\pi$, và de Moivre đã cảm ơn ông trong lần xuất bản thứ hai của cuốn sách, năm 1738.

*Nguồn: MacTutor, "Abraham de Moivre", https://mathshistory.st-andrews.ac.uk/Biographies/De_Moivre/*

**Số nguyên tố trong viên đá ở giữa.** Năm 1845, Joseph Bertrand phỏng đoán rằng giữa một số $n$ từ $2$ trở lên và số gấp đôi của nó luôn có một số nguyên tố. Pafnuty Chebyshev chứng minh điều ấy năm 1850. Về sau, Paul Erdős tìm ra một chứng minh sơ cấp ngắn gọn khi còn là sinh viên mười tám tuổi ở Budapest. Hệ số nhị thức trung tâm làm phần việc chính trong đó, vì mọi số nguyên tố giữa $n$ và $2n$ đều là ước của số này, như ở bậc $20$. Nếu không có số nguyên tố nào như thế thì số ấy sẽ quá nhỏ so với chỗ đứng chính giữa của mình.

*Nguồn: MacTutor, "Paul Erdős", https://mathshistory.st-andrews.ac.uk/Biographies/Erdos/*
