---
title: Viên đá lớn nhất ở giữa
form: 2
quote: "Đồng xu của tôi công bằng lắm. Tôi hỏi mười lần, sáu lần nó gật, bốn lần nó lắc."
by: "Chủ một đồng xu"
---

Oliver đặt bữa trưa của mình vào số năm mươi. Với một trăm tay chèo, cậu nói, hơn một nửa số đội lập được có đúng năm mươi người. Bà trông bậc thang cược ngược lại. Chẳng ai gọi nổi từng ấy đội ra bến, nên bà dốc hết túi tiền xu lên bàn bếp.

"Mỗi đồng xu là một tay chèo," bà nói. "Ngửa thì đi, sấp thì ở lại."

Đổi như vậy là công bằng. Tung một đồng xu cân đối thì hai mặt có khả năng như nhau. Trong hai kết quả có một kết quả thuận lợi, nên xác suất ra mặt ngửa là $\frac12$. Tung nhiều lần thì ta viết thành dãy, chẳng hạn ngửa, sấp, sấp. Mọi dãy dài như nhau có khả năng như nhau, và **xác suất** là số dãy thuận lợi chia cho tổng số dãy.

Một dãy của một trăm lần tung chính là một đội lấy từ một trăm tay chèo. Vậy câu hỏi bây giờ là: xác suất để có đúng một nửa mặt ngửa có lớn hơn $\frac12$ không?

## Mười đồng xu

Hai bạn bắt đầu với mười đồng xu và hai mươi lượt tung, mỗi lượt cả mười đồng cùng rơi xuống bàn. Sau mỗi lượt, một người đếm số mặt ngửa.

![Hình 1. Hai mươi lượt tung mười đồng xu. Mỗi chấm là một lượt. Năm mặt ngửa xuất hiện năm lần.](figs/01-vi.svg)

Trong hai mươi lượt có năm lượt ra đúng năm mặt ngửa, chưa được đến một nửa. "Xui quá," Oliver nói. Nhưng ở đây thì vận may tính được. Nếu phân biệt được các đồng xu với nhau thì mười đồng rơi theo $2\cdot2\cdots2=2^{10}=1024$ cách. Số cách ra năm mặt ngửa là số đội năm người chọn từ mười tay chèo, và viên đá ấy nằm ở chính giữa bậc $10$, tại vị trí $5$:

$$\binom{10}5=252,\qquad \frac{252}{1024}\approx0{,}246.$$

(Dấu $\approx$ nghĩa là đã làm tròn.)

Vậy cứ khoảng bốn lượt thì có một lượt được đúng nửa ngửa nửa sấp, và năm lần trong hai mươi lượt là chuyện bình thường. Số $\binom{2n}n$ nằm giữa một bậc chẵn gọi là **hệ số nhị thức trung tâm**. Oliver đúng ở một điểm: đó là số lớn nhất của bậc. Nhưng số lớn nhất của một bậc chưa chắc đã hơn một nửa cả bậc.

![Hình 2. Bậc 10 vẽ thành một hàng cột. Cột giữa cao nhất, thế mà ba phần tư số trường hợp vẫn nằm ở hai bên.](figs/02-vi.svg)

## Vì sao ở giữa là lớn nhất

Nhìn hình vẽ của bậc $10$ thì thấy ngay. Còn với các bậc khác, Alice muốn có lý do.

Hãy đi dọc bậc này từ trái sang phải và ở mỗi viên đá hỏi xem viên kế tiếp sinh ra từ đó như thế nào. Ở vị trí $4$ là số $210$, số đội bốn người. Mỗi đội ấy có thể nhận thêm một người trong $6$ người còn trên bến. Vậy có $210\cdot6=1260$ cặp gồm một đội và một người mới. Mỗi đội năm người xuất hiện ở đó mấy lần? Ai trong $5$ người cũng có thể là người đến sau cùng, nên đội ấy xuất hiện $5$ lần. Và đúng là $1260:5=252$. Từ $210$ sang $252$, ta nhân với $\frac65$.

Ở vị trí nào cũng đếm được như thế. Tử số là số người còn trên bến, mẫu số là số người của đội mới.

| Từ vị trí | Sang vị trí | Thừa số | Con số |
|---|---|---|---|
| $0$ | $1$ | $\frac{10}1$ | $1\to10$ |
| $1$ | $2$ | $\frac92$ | $10\to45$ |
| $2$ | $3$ | $\frac83$ | $45\to120$ |
| $3$ | $4$ | $\frac74$ | $120\to210$ |
| $4$ | $5$ | $\frac65$ | $210\to252$ |
| $5$ | $6$ | $\frac56$ | $252\to210$ |

Tử số giảm, mẫu số tăng, nên qua mỗi vị trí thừa số lại nhỏ đi. Chừng nào số người còn trên bến nhiều hơn số người của đội mới thì thừa số lớn hơn $1$ và số trên đá tăng dần. Qua giữa bậc, thừa số nhỏ hơn $1$ và cứ thế nhỏ hơn $1$ mãi, nên số trên đá giảm dần.

![Hình 3. Từ viên đá này sang viên đá kế tiếp ở bậc 10. Đến giữa bậc thì thừa số nào cũng lớn hơn 1, qua giữa bậc thì thừa số nào cũng nhỏ hơn 1.](figs/03-vi.svg)

Bậc lẻ không có viên nào nằm ở chính giữa. Ở bậc $9$, thừa số từ vị trí $4$ sang vị trí $5$ là $\frac55=1$. Vì vậy hai viên đá cùng đứng đầu, $126$ và $126$.

::: {.verse}
**Năm mươi**

| Trăm đồng xu, đoán năm mươi,
| Không đâu đoán khéo bằng người ngồi đây.
| Cột cao nhất ở giữa này,
| Cao thì cao thật, bữa nay mất rồi.
| Đoán hay đến mấy, bạn ơi,
| Mười phen thua chín, đừng ngồi trách xu.
:::

## Thêm hai đồng xu

Thế còn một trăm đồng? Alice không muốn nhân những số có ba mươi chữ số. Cô chỉ hỏi xem thêm hai đồng xu thì xác suất thay đổi ra sao. Với hai lần tung, xác suất là $\frac24=\frac12$, vì trong bốn dãy có hai dãy gồm một ngửa một sấp.

Với bốn lần tung, có $\binom42=6$ dãy nửa ngửa nửa sấp, và $6:16=0{,}375$. Với sáu lần tung có $\binom63=20$ dãy, và $20:64\approx0{,}313$. Có gì thay đổi? Hãy đặt hai công thức của chương 2 cạnh nhau:

$$\binom42=\frac{4\cdot3\cdot2\cdot1}{(2\cdot1)(2\cdot1)},\qquad\binom63=\frac{6\cdot5\cdot4\cdot3\cdot2\cdot1}{(3\cdot2\cdot1)(3\cdot2\cdot1)}.$$

| Thêm vào khi tung sáu lần | Xác suất được |
|---|---|
| $6\cdot5$ trên tử | nhân với $30$ |
| $3\cdot3$ dưới mẫu | chia cho $9$ |
| tổng số dãy tăng gấp bốn | chia cho $4$ |

Gộp lại là $\frac{30}{9\cdot4}=\frac{30}{36}=\frac56$. Và đúng là $\frac6{16}\cdot\frac56=\frac{20}{64}$. Với hai đồng xu tiếp theo, cũng phép tính ấy cho $\frac{8\cdot7}{4\cdot4\cdot4}=\frac78$, và cứ thế. Vậy xác suất nửa ngửa nửa sấp là một tích. Tích bắt đầu bằng $\frac12$ của hai lần tung, rồi cứ thêm hai đồng xu là thêm một thừa số. Với mười lần tung, ta có

$$\frac12\cdot\frac34\cdot\frac56\cdot\frac78\cdot\frac9{10}=\frac{252}{1024}.$$

Thừa số nào cũng nhỏ hơn $1$, nên cứ thêm hai đồng xu là xác suất giảm. Nhưng các thừa số càng lúc càng gần $1$. Biết đâu xác suất sẽ dừng lại ở một mức nào đó, chẳng hạn một phần năm?

Bà cụ viết một tích thứ hai bên dưới tích thứ nhất, với những phân số xen vào giữa các phân số ở trên.

$$\frac23\cdot\frac45\cdot\frac67\cdot\frac89\cdot\frac{10}{11}$$

Mỗi phân số ở dưới lớn hơn một chút so với phân số ở ngay trên. $\frac12$ còn thiếu một phần hai mới đủ $1$, $\frac23$ chỉ thiếu một phần ba. $\frac34$ còn thiếu một phần tư, $\frac45$ chỉ thiếu một phần năm. Vậy tích thứ hai lớn hơn tích thứ nhất. Giờ hãy nhân hai tích với nhau. Khi ấy hai số $2$ triệt tiêu nhau, hai số $3$ cũng vậy, cứ thế đến số $10$. Chỉ còn lại $\frac1{11}$.

![Hình 4. Hai tích xen kẽ vào nhau. Chỉ còn lại số 1 ở đầu và số 11 ở cuối.](figs/04-vi.svg)

Tích thứ nhất nhân với tích lớn hơn được $\frac1{11}$. Vậy tích thứ nhất nhân với chính nó thì nhỏ hơn $\frac1{11}$. Với một trăm lần tung, cũng phép tính ấy kết thúc ở $\frac1{101}$. Mà $0{,}1\cdot0{,}1=\frac1{100}$ đã lớn hơn $\frac1{101}$, nên xác suất nhỏ hơn $0{,}1$. Với một triệu lần tung, bình phương của xác suất nhỏ hơn một phần triệu, nên xác suất nhỏ hơn một phần nghìn. Bạn nêu ra số nào lớn hơn $0$ cũng được: thêm đủ nhiều đồng xu thì xác suất sẽ xuống thấp hơn số ấy.

| Số lần tung | Viên đá ở giữa | Tổng số dãy | Xác suất nửa ngửa nửa sấp |
|---|---|---|---|
| $2$ | $2$ | $4$ | $0{,}5$ |
| $4$ | $6$ | $16$ | $0{,}375$ |
| $10$ | $252$ | $1024$ | $0{,}246$ |
| $20$ | $184\,756$ | $1\,048\,576$ | $0{,}176$ |
| $100$ | một số có $30$ chữ số | một số có $31$ chữ số | $0{,}080$ |

Dòng cuối do máy tính ra. Đúng năm mươi mặt ngửa trong một trăm lần tung chỉ xảy ra trong khoảng tám trường hợp trên một trăm, chưa được một phần mười hai.

## Vậy những trường hợp kia ở đâu?

Oliver mất bữa trưa nhưng vẫn chưa hiểu. Tối hôm trước, bên tấm bảng đen, hai bạn đã biết rằng gần như mọi đội lấy từ một trăm tay chèo đều có từ bốn mươi đến sáu mươi người. Sao bây giờ chỉ có tám phần trăm số đội có đúng năm mươi người?

Từ $40$ đến $60$ có $21$ số, và chúng chia nhau các trường hợp. Bốn mươi chín mặt ngửa có xác suất $0{,}078$, gần bằng năm mươi. Từ $45$ đến $55$ mặt ngửa có mười một viên đá, và gộp lại chúng chiếm khoảng $73$ trường hợp trên một trăm.

![Hình 5. Một trăm lần tung. Cột cam là đúng năm mươi, còn các cột từ 45 đến 55 chiếm khoảng 73 trong 100 trường hợp.](figs/05-vi.svg)

Cũng có thể nói viên đá ở giữa lớn chừng nào mà không cần tích. Ở bậc $2n$, số ấy vào khoảng $4^n$ chia cho căn bậc hai của $\pi n$, trong đó $\pi$ là số pi quen thuộc của đường tròn. Với một trăm lần tung, cách này cho $0{,}0798$ thay vì $0{,}0796$. Đường tròn sao lại lạc vào đám tiền xu? Chương 12 của tập N1 sẽ chỉ ra. Ở đây ta tạm công nhận.

## Con đường đã đi

![Hình 6. Tung càng nhiều thì đúng một nửa càng hiếm, còn gần một nửa thì gần như chắc chắn.](figs/06-vi.svg)

Bà cụ ăn nửa bữa trưa rồi trả lại nửa kia, vì cậu vốn muốn một nửa mà. Năm mươi vẫn là con số đoán tốt nhất. Nhưng cứ $100$ trường hợp thì đoán thế sai khoảng $92$.

Oliver đã ghi lại một lượt tung, từng đồng một theo thứ tự, và bây giờ cậu nhìn vào thứ tự ấy. Có sáu ngửa và bốn sấp, và ngửa dẫn trước từ đồng đầu tiên cho đến đồng cuối cùng. Khi một bên thắng sáu bốn thì chuyện thường diễn ra như thế ư?

## Bí mật toán học

> **Định nghĩa.** **Hệ số nhị thức trung tâm** là $\binom{2n}n$, số nằm chính giữa bậc $2n$.
>
> **Số lớn nhất của một bậc.** Với $0\le k<n$ ta có
>
> $$\binom n{k+1}=\binom nk\cdot\frac{n-k}{k+1}.$$
>
> Thừa số này lớn hơn $1$ chừng nào $k+1<n-k$, và nhỏ hơn $1$ kể từ khi $k+1>n-k$. Vậy các số của một bậc tăng cho đến giữa rồi giảm. Nếu $n$ chẵn thì số duy nhất ở chính giữa là số lớn nhất. Nếu $n$ lẻ thì hai số ở giữa bằng nhau và cùng lớn nhất.
>
> **Nửa ngửa nửa sấp.** Tung một đồng xu cân đối $2n$ lần, với $n\ge1$, thì xác suất để có đúng $n$ mặt ngửa là
>
> $$p_n=\frac{\binom{2n}n}{4^n}=\frac12\cdot\frac34\cdot\frac56\cdots\frac{2n-1}{2n}.$$
>
> **Giảm nhanh đến đâu.** Với $n\ge1$ ta có
>
> $$\frac1{4n}\le p_n^2<\frac1{2n+1}.$$
>
> Nửa bên phải là phép tính với tích thứ hai. Nửa bên trái suy ra từ một tích thứ ba, $\frac12\cdot\frac23\cdot\frac45\cdots\frac{2n-2}{2n-1}$. Sau $\frac12$, mỗi phân số của tích này nhỏ hơn một chút so với phân số tương ứng trong $p_n$: $\frac23$ nhỏ hơn $\frac34$, $\frac45$ nhỏ hơn $\frac56$. Vậy tích thứ ba không lớn hơn $p_n$. Nhân với $p_n$ thì được $\frac1{4n}$, vì gần như mọi thứ lại triệt tiêu nhau. Với $n=50$, hai chặn dưới và trên này cho biết xác suất nằm giữa $0{,}0707$ và $0{,}0996$. Mọi xác suất ở đây đều là phân số trên những dãy có khả năng như nhau: tử số là số dãy thuận lợi, mẫu số là tổng số dãy.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Thừa số từ viên này sang viên kế tiếp | Đội chèo nhận thêm một người | Tính viên kế tiếp mà không cần các bậc phía trên |
| Viên đá lớn nhất | Thừa số xuống dưới $1$ chỉ một lần | Tìm con số nên đoán |
| Hệ số nhị thức trung tâm | Cột cao nhất | Đếm các dãy nửa ngửa nửa sấp |
| Tích cho xác suất | Thêm hai đồng xu | Cho thấy xác suất giảm |
| Tích thứ hai | Các phân số xen kẽ vào nhau | Cho thấy xác suất xuống thấp hơn mọi số lớn hơn $0$ |

## Thử nghĩ xem

1. Trong một gia đình có bốn người con, hai gái hai trai có dễ xảy ra hơn ba người cùng giới và một người khác giới không? Coi như gái và trai có khả năng như nhau.
2. Ở bậc $20$, số chính giữa là $184\,756=4\cdot11\cdot13\cdot17\cdot19$. Vì sao mọi số nguyên tố giữa $10$ và $20$ đều phải có mặt trong đó?
3. Giả sử ta chỉ biết tổng của bậc $10$ mà không biết viên đá nào. Làm sao vẫn chắc rằng số lớn nhất trong mười một số ấy không nhỏ hơn $1024:11$?

::: {.answers}
**Lời giải.** 1. Không. Có $16$ dãy có khả năng như nhau. Hai gái hai trai chiếm $6$ dãy. Ba gái một trai chiếm $4$ dãy, ba trai một gái cũng $4$ dãy, cộng lại là $8$. Viên đá ở giữa là lớn nhất, nhưng ở đây phải đọ với hai viên khác gộp lại. 2. Dùng công thức của chương 2: tử số là $20\cdot19\cdots11$, mẫu số là $10\cdot9\cdots1$. Các số nguyên tố $11$, $13$, $17$ và $19$ nằm trên tử. Dưới mẫu chỉ có các số đến $10$, không số nào triệt tiêu được những số nguyên tố ấy. Vì thế chúng ở lại trong kết quả. 3. Nếu cả mười một số đều nhỏ hơn $1024:11$ thì tổng của chúng nhỏ hơn $1024$. Vậy ít nhất một số phải bằng hoặc lớn hơn trung bình cộng, vào khoảng $93$. Con số thật là $252$.
:::

## Ghi chú lịch sử

**Một tập sách mỏng bằng tiếng Latinh.** Abraham de Moivre hỏi các số ở giữa một bậc sẽ ra sao khi bậc ấy nằm sâu tít phía dưới. Ông in câu trả lời thành một tập sách mỏng, đề tháng 11 năm 1733. Trong đó có đường cong mà ngày nay người ta gọi là đường cong hình chuông. Có một hằng số lúc đầu ông chỉ tính được giá trị bằng số. James Stirling phát hiện ra trong hằng số ấy có một đường tròn ẩn mình, đó là căn bậc hai của $2\pi$, và de Moivre đã cảm ơn ông trong lần xuất bản thứ hai của cuốn sách, năm 1738.

*Nguồn: MacTutor, "Abraham de Moivre", https://mathshistory.st-andrews.ac.uk/Biographies/De_Moivre/*

**Số nguyên tố trong viên đá ở giữa.** Năm 1845, Joseph Bertrand phỏng đoán rằng giữa một số $n$ từ $2$ trở lên và số gấp đôi của nó luôn có một số nguyên tố. Pafnuty Chebyshev chứng minh điều ấy năm 1850. Về sau, Paul Erdős tìm ra một chứng minh sơ cấp ngắn gọn khi còn là sinh viên mười tám tuổi ở Budapest. Hệ số nhị thức trung tâm làm phần việc chính trong đó, vì mọi số nguyên tố giữa $n$ và $2n$ đều là ước của số này, như ở bậc $20$. Erdős chỉ ra rằng nếu thiếu những số nguyên tố ấy thì số này buộc phải nhỏ hơn giá trị thật.

*Nguồn: MacTutor, "Paul Erdős", https://mathshistory.st-andrews.ac.uk/Biographies/Erdos/*
