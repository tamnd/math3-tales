---
title: Hàng móc kéo dài mãi
form: 2
quote: "Tôi đã ra đến biển. Xin gửi thêm móc."
by: "Bác thợ, viết ở mặt sau mẩu giấy"
---

Chiều muộn thứ Bảy, người ta tìm thấy bác thợ trên cây cầu ở bến cảng. Bác đang vặn cái móc số 700. Sau lưng bác, thanh treo mới bằng đồng chạy ngược qua cầu, xuyên chợ cá, qua nhà thờ, leo các bậc thềm nhà hát rồi vào tiền sảnh, nơi bác bắt đầu từ sáng.

Bác là người cẩn thận, và trong túi áo gi lê của bác có một mẩu giấy với nét chữ của Oliver. Giấy ghi: "Thanh treo mới cho tiền sảnh. Đánh số các móc 1, 2, 3 và cứ thế tiếp tục." Bác đã làm đúng như vậy. Oliver thì định bảo là bốn mươi móc. Cậu viết giấy giúp ông Loxenn, người đã giữ phòng gửi áo năm mươi năm và chỉ còn làm nốt cuối tuần này, và có mấy chữ còn nằm lại trong ruột bút chì: "đến bốn mươi".

Alice nhìn dọc thanh treo dài một trăm bốn mươi mét và nghĩ rằng bác thợ đã hiểu ra một điều. Nếu không ai bảo dừng thì sau mỗi cái móc lại có một cái móc nữa. Một hàng kéo dài mãi như thế là thứ gì vậy?

## Một quy tắc cho mọi con số

Không người thợ nào làm xong nổi một hàng như thế, cũng không tờ giấy nào đủ dài để chép ra. Vậy mà chỉ một dòng là nói được hết. Các móc cách đều nhau 20 xentimét. Vậy móc $n$ cách tường $20n$ xentimét.

| Móc $n$ | 1 | 2 | 3 | 40 | 700 |
|---|---:|---:|---:|---:|---:|
| Vị trí, tính bằng xentimét | 20 | 40 | 60 | 800 | 14000 |

Mỗi con số có đúng một câu trả lời. Đây là một hàm, như ở mục 5.1, và tập xác định của hàm gồm các số 1, 2, 3 và cứ thế mãi. Hàm trên các số ấy được gọi là một **dãy**. Chưa ai hỏi đến móc 1000000 thì cũng không sao. Quy tắc đã có sẵn câu trả lời, và mấy chữ "cứ thế tiếp tục" hứa đúng điều đó.

Với dãy, người ta viết con số nhỏ và thấp xuống: $a_n$ thay cho $a(n)$, đọc là "a n". Nhiều dãy bắt đầu bằng $a_0$, vì số 0 cũng là số tự nhiên. Dãy của chúng ta bắt đầu từ 1, chỉ vì móc áo thì đếm từ 1.

![Hình 1. Thanh treo từ tiền sảnh đến cây cầu ở bến cảng. Mẩu giấy không nói phải dừng ở đâu.](figs/01-vi.svg)

::: {.verse}
**Cứ thế tiếp đi**

| Giấy rằng: cứ thế tiếp đi,
| thợ ta cứ thế, có gì mà sai.
| Qua nhà thờ, tới chợ ngoài,
| móc theo chân bác, nối dài ra sông.

| Trên cầu gió thổi mênh mông,
| bác còn vặn mãi nếu không ai tìm.
:::

Khi vẽ dãy này, ta được một điểm bên trên mỗi con số, còn ở giữa thì không có gì. Không có cái móc số hai rưỡi. Oliver muốn nối các điểm bằng một nét cho đỡ trống trải. Nhưng nét nối ấy sẽ bảo rằng trong các khoảng hở cũng có thứ gì đang treo.

![Hình 2. Vị trí của sáu cái móc đầu tiên. Đồ thị gồm những điểm rời nhau, vì tập xác định chỉ có các số 1, 2, 3 và cứ thế mãi.](figs/02-vi.svg)

## Một hàng khác với một đống

Trong tiền sảnh, trên khoảng tường ngắn đối diện, bác thợ còn làm một việc khác: hai hàng biển nhỏ. Mặt sau mẩu giấy ghi: "Biển: áo và ô." Thế là bác vẽ áo cho móc 1, ô cho móc 2, áo cho móc 3, cứ lần lượt như vậy. Ở hàng dưới bác bắt đầu bằng ô, vì chổi còn dính màu xanh.

Oliver đi kiểm tra. Hàng trên có áo và ô. Hàng dưới có áo và ô. Vậy hai hàng giống nhau, cậu bảo, và đánh dấu vào danh sách.

![Hình 3. Hai hàng biển. Cả hai có cùng hai hình vẽ, thế mà ở móc nào chúng cũng khác nhau.](figs/03-vi.svg)

Rồi vị khách đầu tiên của buổi tối đến, hỏi móc 1 và muốn biết ở đó treo gì. Theo hàng trên là áo, theo hàng dưới là ô. Oliver đã so sánh hai cái **đống**. Tập các giá trị của cả hai hàng đều là $\{\text{áo},\text{ô}\}$, mà tập hợp thì không biết cái gì đứng trước, cũng không biết mỗi thứ có mặt mấy lần. Còn hàng là một hàm, và hai hàm có cùng tập xác định, cùng tập đích chỉ bằng nhau khi chúng khớp nhau ở mọi chỗ. Ở đây chúng chẳng khớp chỗ nào.

Vậy một dãy có thể kéo dài mãi mà vẫn chỉ có hai giá trị. Với các số cũng thế: $(-1)^n$ cho $1,-1,1,-1$ và cứ thế mãi, nếu bắt đầu từ $n=0$.

Thêm mấy chữ còn thiếu vào thì thanh treo có điểm cuối, và ta được một hàm trên các số từ 1 đến 40. Đó là một **bộ** hữu hạn. Cặp có thứ tự $(a,b)$ là bộ nhỏ nhất đáng để ý: cặp ấy cho biết thứ gì đứng ở chỗ 1 và thứ gì đứng ở chỗ 2. Vì thế $(a,b)$ và $(b,a)$ khác nhau nếu $a\neq b$, dù hai tập hợp $\{a,b\}$ và $\{b,a\}$ bằng nhau.

Có những dãy không cho biết ngay từng chỗ. Một dãy như thế bắt đầu bằng 0 và 1, rồi mỗi số là tổng của hai số đứng trước: 0, 1, 1, 2, 3, 5, 8. Muốn biết số ở chỗ 700, ta phải đi bộ tới đó như bác thợ. Vì sao quy tắc kiểu ấy cho đúng một dãy thì Chương 7 sẽ chứng minh.

## Những chiếc hộp có tên

Dưới quầy, ông Loxenn có năm chiếc hộp đựng đồ bỏ quên, mỗi buổi tối từ đầu tuần đến giờ một hộp.

| Hộp | Trong hộp có gì |
|---|---|
| thứ Hai | một chiếc găng tay |
| thứ Ba | không có gì |
| thứ Tư | một chiếc ô và một chìa khóa |
| thứ Năm | một chiếc găng tay |
| thứ Sáu | một chiếc mũ |

Đây cũng là một hàm. Đưa vào một ngày, nhận ra một tập hợp đồ vật, và thứ Ba thì nhận được tập hợp rỗng. Khi các giá trị là tập hợp, ta nói đó là một **họ tập hợp đánh theo chỉ số**. Mấy chữ "đánh theo chỉ số" nghĩa là mỗi tập hợp có đeo một tấm biển tên. Ở Chương 4, những họ như thế đã được lấy hợp và lấy giao, và bây giờ ta mới biết chúng là gì. Biển tên không cần có thứ tự, cũng không cần là số. Dùng ngày cũng được, dùng thành phố, hay tên các ca sĩ cũng được.

![Hình 4. Một họ tập hợp. Mỗi buổi tối có một chiếc hộp, và chiếc hộp là một tập hợp những đồ bỏ quên.](figs/04-vi.svg)

## Có thể có bao nhiêu buổi tối?

Giáo sư Abel đi dọc thanh treo từ bến cảng về, và mang theo một câu hỏi. Có ba chiếc áo, hai cái móc, móc được phép dùng chung. Có bao nhiêu cách treo?

Oliver đáp là sáu, vì ba nhân hai bằng sáu. Alice ngồi vẽ, và vẽ được tám.

![Hình 5. Mọi cách treo ba chiếc áo lên hai cái móc.](figs/05-vi.svg)

Không vẽ cũng tính được. Chiếc áo thứ nhất có 2 cách. Áo ấy chọn móc nào thì chiếc thứ hai vẫn có 2 cách, chiếc thứ ba cũng vậy: $2\cdot2\cdot2=8$. Oliver đã nhân số áo với số móc, nhưng mỗi chiếc áo tự chọn cho mình, và ta phải nhân các lượt chọn với nhau. Với $m$ chiếc áo và $n$ cái móc, ta được $n\cdot n\cdots n$ có $m$ thừa số, tức là $n^m$.

Buổi tối không có chiếc áo nào nghe như một trường hợp khó. Có bao nhiêu cách để chẳng treo gì cả? Một cách: thanh treo cứ để nguyên, và không ai làm sai điều gì. Công thức cho $n^0=1$, và có vẻ rất hài lòng vì đã nói đúng.

Nếu không được chung móc thì số lựa chọn giảm dần. Với ba chiếc áo và năm cái móc, chiếc thứ nhất có 5 cách, chiếc thứ hai có 4, chiếc thứ ba có 3. Vậy có $5\cdot4\cdot3=60$ cách trong số $5^3=125$ cách.

Còn nếu với mỗi chiếc trong ba chiếc áo, ta chỉ hỏi "ở lại hay về nhà?", thì mỗi lần trả lời đủ ba câu là một hàm đến $\{0,1\}$, với 1 nghĩa là ở lại. Mỗi hàm như thế ứng với đúng một tập hợp những chiếc áo ở lại. Vậy một tập hợp có 3 phần tử thì có $2^3=8$ tập con. Con số này đã gặp ở Chương 4, và bây giờ ta thấy lũy thừa ấy từ đâu ra.

Mã số bí mật của thẻ ngân hàng cũng là một bộ như thế: bốn chỗ, mười chữ số, nên có $10^4=10000$ khả năng. Nếu không chữ số nào được lặp lại thì chỉ còn $10\cdot9\cdot8\cdot7=5040$. Ai cấm lặp lại chữ số là làm cho mã dễ đoán hơn.

## Con đường đã đi

![Hình 6. Dãy, bộ, họ, và số các hàm.](figs/06-vi.svg)

::: {.verse}
**Hàng và đống**

| Đổ hàng xuống đất thành chồng,
| biết trong có áo, mà không biết đầu.
| Hai hàng muốn biết giống nhau
| phải so từng chỗ, trước sau rõ ràng.

| Lệch nhau một móc đầu hàng
| thì là hai dãy, dẫu mang cùng đồ.
:::

Thanh treo được cắt ngay sau móc 40, phần còn lại bến cảng giữ làm lan can. Oliver viết thêm mấy chữ thiếu vào mẩu giấy, để dành cho lần sau. Khi cậu trở lại quầy, ở đó đã có một ô cửa nhỏ với song sắt, dựng sẵn cho Chủ nhật. Sau ô cửa sẽ có một người thư ký ngồi, để kiểm tra mọi quy tắc trước khi ông Loxenn nghỉ hẳn. Nghe nói người ấy chỉ biết hai từ, "đúng" và "không". Làm sao thuyết phục được một người như thế?

## Bí mật toán học

> **Dãy.** Một dãy trong tập hợp $A$ là một hàm $a:\mathbb N\to A$. Ta viết $a_n$ thay cho $a(n)$ và viết $(a_n)$ để chỉ cả dãy. Nếu đếm từ 1 thì tập xác định là $\{1,2,3,\dots\}$.
>
> **Bộ hữu hạn.** Một bộ $(x_1,\dots,x_n)$ trong $A$ là một hàm từ $\{1,\dots,n\}$ đến $A$. Cặp $(a,b)$ là bộ có độ dài 2.
>
> **Họ.** Một họ tập hợp đánh theo chỉ số $(A_i)_{i\in I}$ là một hàm cho ứng với mỗi $i\in I$ một tập hợp $A_i$. Tập chỉ số $I$ có thể là tập hợp bất kỳ.
>
> **Đếm các hàm.** Nếu $|A|=m$ và $|B|=n$ thì có $n^m$ hàm từ $A$ đến $B$. Từ tập hợp rỗng có đúng một hàm, gọi là hàm rỗng. Số đơn ánh là $n(n-1)\cdots(n-m+1)$ khi $1\le m\le n$, và bằng 0 khi $m>n$.
>
> **Tập con.** Với $S\subseteq A$, đặt $\chi_S(a)=1$ nếu $a\in S$, và $\chi_S(a)=0$ nếu không. Quy tắc $S\mapsto\chi_S$ là song ánh từ các tập con của $A$ đến các hàm $A\to\{0,1\}$. Vậy $A$ có $2^m$ tập con.

Chữ $\chi$ là chữ Hy Lạp, đọc là "khi". Hàm $\chi_S$ là danh sách trả lời cho cùng một câu hỏi, hỏi từng phần tử một: bạn có thuộc $S$ không?

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Dãy $a_n$ | Thanh treo ra tận bến cảng | Để tả một hàng vô tận trong một dòng |
| Hàng và đống | Hai hàng biển áo và ô | Để thấy rằng thứ tự và sự lặp lại đều đáng kể |
| Bộ hữu hạn | Mấy chữ "đến bốn mươi" | Để coi cặp và bộ là những hàm |
| Họ tập hợp đánh theo chỉ số | Những chiếc hộp cho từng ngày | Để đeo biển tên cho nhiều tập hợp |
| Có $n^m$ hàm | Mỗi chiếc áo tự chọn móc | Để đếm mọi khả năng |

## Thử nghĩ xem

1. Hãy viết năm số hạng đầu của $c_n=n^2-n$, bắt đầu từ $n=0$. Dãy này có phải là đơn ánh không?
2. Có bao nhiêu cách treo hai chiếc áo lên ba cái móc? Trong đó bao nhiêu cách không có móc chung? Bao nhiêu cách không có móc trống?
3. Dãy 1, 2, 1, 2 cứ thế mãi, và dãy 1, 2, 2, 1, 2, 2 cứ thế mãi, có cùng tập các giá trị. Chúng khác nhau lần đầu ở chỗ thứ mấy?

::: {.answers}
**Lời giải.** 1. Các số hạng là 0, 0, 2, 6, 12. Dãy không phải là đơn ánh, vì $c_0=c_1=0$. 2. Có $3^2=9$ cách. Trong đó $3\cdot2=6$ cách không có móc chung. Không có cách nào dùng hết các móc, vì hai chiếc áo không thể treo kín ba cái móc. 3. Ở chỗ thứ ba: dãy đầu có 1, dãy sau có 2.
:::

## Ghi chú lịch sử

**Bản nhạc dài 639 năm.** Trong một nhà thờ ở Halberstadt, nước Đức, một cây đàn ống đang chơi một bản nhạc của John Cage. Tên bản nhạc có kèm lời dặn "chậm hết mức có thể", và ở đó người ta làm theo rất nghiêm túc: bản nhạc sẽ kéo dài 639 năm. Buổi diễn bắt đầu ngày 5 tháng 9 năm 2001 bằng một dấu lặng, nên suốt một thời gian dài chỉ nghe thấy tiếng ống bễ và tiếng gió. Ngày kết thúc được định vào năm 2640. Lần đổi âm thứ mười bảy được ấn định vào ngày 5 tháng 8 năm 2026. Bản nhạc cũng là một bộ, cho biết ở mỗi thời điểm vang lên âm nào, và phần lớn giá trị của bộ này sẽ không ai đang sống hôm nay được nghe.

*Nguồn: John-Cage-Orgel-Stiftung Halberstadt, aslsp.org.*

**Ván cờ không bắt buộc phải hết.** Một luật cờ vua cũ của Đức nói rằng ván cờ hòa nếu cùng một chuỗi nước đi lặp lại ba lần liền nhau. Vậy ván cờ nào cũng phải kết thúc ư? Năm 1929, Max Euwe, người về sau trở thành nhà vô địch thế giới, chứng tỏ là không. Ông tìm ra một dãy gồm hai ký hiệu 0 và 1, trong đó không đoạn nào lặp lại ba lần liền nhau. Nếu gặp 0 thì đưa hai con mã ra rồi rút về, gặp 1 thì làm thế với hai con mã kia, ván cờ sẽ kéo dài mãi mà không hề phạm luật. Tập các giá trị chỉ có hai phần tử. Tất cả tài nghệ nằm ở thứ tự.

*Nguồn: J.-P. Allouche và J. Shallit, "The ubiquitous Prouhet-Thue-Morse sequence", mục 3.2.*
