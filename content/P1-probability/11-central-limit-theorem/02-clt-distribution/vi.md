---
title: Khi nào hai đường cong gần là một?
form: 2
quote: "Lối nào tôi cũng thồ phô mai lên cả rồi. Đầu gối tôi biết chỗ khác nhau, phô mai thì không."
by: "Con lừa ở dốc bến cảng"
---

Từ bến cảng lên chợ có hai lối, nằm sát bên nhau như một cặp vợ chồng già. Lối bên trái là hai mươi bậc đá, lối bên phải là con dốc phẳng dành cho xe. Cả hai cùng bắt đầu ở một chiếc cọc và cùng kết thúc ở một chiếc cọc, nên người đứng trên tàu nhìn vào chỉ thấy một đường. Con lừa thồ phô mai thì biết rõ hơn, vì lúc đi mũi lừa sát mặt đất: cầu thang toàn là góc, còn con dốc chẳng có góc nào. Dưới chân hai lối ấy, ông quản chợ đứng ôm tấm bảng giá. Từ hôm qua, trên bảng có ghi rằng một đống cột *gần như* là ngọn đồi, và chưa hiểu mình đã viết gì thì ông chưa ngủ yên. Một thứ đầy góc cạnh phải ra sao mới được nói mình gần như là một thứ không có góc nào?

![Hình 1. Cầu thang và con dốc. Hai lối có chung điểm đầu và điểm cuối, nhưng chỉ một lối có góc.](figs/01-vi.svg)

## Số 1 và số 0

Ở hàng đồng hồ cạnh bàn đinh có hai chiếc đồng hồ, mỗi chiếc chỉ có một cây kim, đi hết một vòng trong một phút. Kim của chiếc thứ nhất trôi đều. Kim của chiếc còn lại nhảy từ vạch này sang vạch kia. Mặt đồng hồ ấy có sáu mươi vạch, và ở mỗi vạch kim nghỉ một giây.

Có người ngước nhìn hai chiếc đồng hồ vào một lúc bất kỳ, không hề chọn trước. Ta giả sử không lúc nào trong phút ấy được ưu tiên hơn lúc nào. Khi đó kim trôi có thể ở bất cứ đâu trên mặt đồng hồ, và xác suất để kim nằm trong một cung là độ dài của cung ấy so với cả vòng. Một điểm thì không có độ dài, nên xác suất là 0. Kim nhảy thì luôn đứng ở một trong sáu mươi vạch, mỗi vạch có xác suất 1/60.

![Hình 2. Kim trôi có thể ở bất cứ đâu. Kim nhảy chỉ đứng ở các vạch. Ở đây chỉ vẽ mười hai vạch cho dễ nhìn.](figs/02-vi.svg)

Phân phối của hai cây kim có gần nhau không? Ông quản chợ bắt tay vào việc như mọi người thật thà, tức là đem so từng điểm một. Xác suất để kim chỉ đúng nửa vòng là 1/60 ở chiếc này và 0 ở chiếc kia. Chênh lệch nhỏ, ông lấy làm hài lòng. Rồi ông hỏi tiếp xác suất để kim đứng ở một trong các vạch. Với kim nhảy, đó là 1. Với kim trôi, đó là 0, vì sáu mươi điểm cộng lại vẫn chẳng có độ dài. Hai xác suất không thể nào cách nhau xa hơn thế được nữa.

Ông cho mang tới chiếc đồng hồ tốt hơn, có 600 vạch. Câu trả lời vẫn là 1 và 0. Ông lại đổi sang chiếc 6000 vạch, kim nhảy mà cả chợ không ai nhìn ra, và câu trả lời vẫn cứ là 1 và 0. Thứ cần đổi là câu hỏi. Alice bèn hỏi cách khác: xác suất để kim đi được **không quá** một chỗ nào đó là bao nhiêu?

| Vị trí của kim | 60 vạch | 600 vạch | Kim trôi |
|---|---:|---:|---:|
| đúng nửa vòng | 1/60 | 1/600 | 0 |
| ở một trong các vạch | 1 | 1 | 0 |
| không quá một phần tư vòng | 16/60 = 0,267 | 151/600 = 0,2517 | 0,25 |
| không quá nửa vòng | 31/60 = 0,517 | 301/600 = 0,5017 | 0,5 |
| không quá ba phần tư vòng | 46/60 = 0,767 | 451/600 = 0,7517 | 0,75 |

(Số 16 không sai: từ vạch 0 đến vạch 15 có mười sáu vạch.) Ở ba hàng cuối, mấy chiếc đồng hồ đã xích lại gần nhau. Xác suất của "không quá $x$", tính cho từng chỗ $x$, chính là **hàm phân phối** mà ta đã gặp ở chương 3. Đem vẽ hàm ấy cho hai chiếc đồng hồ thì được một bức hình trông quen quen.

![Hình 3. Xác suất để kim đi được không quá x. Mười hai vạch cho một cầu thang, còn kim trôi cho một con dốc.](figs/03-vi.svg)

Cầu thang không bao giờ thấp hơn con dốc, và cũng không bao giờ cao hơn quá một bậc. Có sáu mươi vạch thì mỗi bậc cao 1/60, có 6000 vạch thì mỗi bậc chỉ còn 1/6000. Từ nay ta sẽ so các phân phối theo cách ấy: không xét từng điểm riêng, mà xét xác suất của "không quá $x$".

## Thợ bánh hẹn chín giờ

Giá mà dừng luôn được ở đây và nói: các phân phối tiến tới một phân phối nếu điều đó đúng với mọi $x$. Nhưng thợ bánh không cho ta dừng. Quầy hàng trong chợ mở lúc chín giờ. Thợ bánh xưa nay chưa lần nào mở đúng giờ, và đã hứa sẽ sửa. Anh sửa mình theo một quy tắc hẳn hoi: ngày thứ $n$, anh mở quầy sau chín giờ $1/n$ giờ. Ông quản chợ lập một cuốn sổ, mỗi ngày trả lời hai câu hỏi. Alice đã ghi tiếp cho cả những ngày chưa tới, và ở hàng cuối là một thợ bánh đúng giờ.

| Ngày | Mở sau chín giờ | Lúc 9 giờ 6 phút đã mở chưa? | Đúng chín giờ đã mở chưa? |
|---:|---:|---|---|
| 1 | 60 phút | chưa | chưa |
| 2 | 30 phút | chưa | chưa |
| 10 | 6 phút | rồi | chưa |
| 60 | 1 phút | rồi | chưa |
| 3600 | 1 giây | rồi | chưa |
| đúng giờ | 0 | rồi | rồi |

Ai công tâm cũng phải nhận rằng thợ bánh này càng ngày càng giống một thợ bánh đúng giờ. Với mỗi thời điểm sau chín giờ, kể từ một ngày nào đó, hai người có cùng câu trả lời. Với mỗi thời điểm trước chín giờ thì hai người giống nhau ngay từ đầu: cả hai cùng chưa mở. Riêng lúc đúng chín giờ, cuốn sổ ghi chưa, chưa, rồi lại chưa, và sẽ ghi như thế mãi mãi.

![Hình 4. Xác suất để quầy bánh đã mở vào thời điểm x. Xác suất ấy chỉ là 0 hoặc 1, vì thợ bánh chẳng phó mặc điều gì cho may rủi. Các bậc tiến sát tới bậc của người đúng giờ, nhưng riêng lúc chín giờ thì không bao giờ bằng được.](figs/04-vi.svg)

Chín giờ thì có gì khó đến vậy? Đó là chỗ duy nhất mà hàm phân phối của người đúng giờ nhảy vọt, từ 0 lên 1. Toàn bộ xác suất dồn vào một khoảnh khắc, nên trễ một giây là mất tất cả. Vì thế, ở chỗ giới hạn nhảy vọt, ta không hỏi. Ta chẳng mất gì, vì những chỗ ngay trước và ngay sau đó đã kể đủ chuyện. Bây giờ ý tưởng đã trọn vẹn. Một dãy phân phối **hội tụ theo phân phối** tới một phân phối, nếu xác suất "không quá $x$" của chúng tiến tới xác suất "không quá $x$" của phân phối ấy, tại mỗi $x$ mà giới hạn không nhảy. Hàm phân phối của đường cong chuẩn không nhảy ở đâu cả. Vì vậy với ngọn đồi, ta được hỏi tại mọi $x$, và đó đúng là điều định lý ở truyện 11.1 nói.

::: {.verse}
**Thợ bánh sửa mình**

| "Chín giờ tôi mở cửa!"
| Ngày một, mở lúc mười.
| Ngày hai thì chín rưỡi,
| Khách đợi, khách phì cười.
|
| Ngày sáu mươi, khá lắm,
| Chỉ trễ một phút thôi.
| Sổ vẫn ghi: "Chưa mở",
| Chín giờ đúng, than ôi!
|
| "Sớm hơn, xin cứ hỏi,
| Muộn hơn, hỏi cũng hay.
| Đúng chín giờ có bậc,
| Ai đo người chỗ này!"
:::

## Chín vạch phấn

Alice vẫn chưa yên lòng. Ở mỗi chỗ, độ chênh sẽ nhỏ dần, cô nói, nhưng mỗi chỗ lại bắt ta chờ một lúc khác nhau. Lỡ đâu lúc nào cũng còn một chỗ chênh nhiều, hôm nay ở đây, ngày mai ở kia, như con chuột chạy dưới tấm thảm? Ông quản chợ tái mặt. Có vô số chỗ, mà chỉ còn một tuần nữa là đến phiên chợ lớn.

Oliver mượn viên phấn, đi ngược lên dốc và vạch chín vạch, ở 1/10, 2/10, cứ thế cho đến 9/10 chiều cao. "Chừng này là đủ," cậu nói, và cậu nói đúng. Ta thử xem vì sao. Cả hai lối đều chỉ đi lên. Hàm phân phối nào cũng thế: khi $x$ tăng, "không quá $x$" cho phép nhiều trường hợp hơn, nên xác suất không thể giảm. Giữa hai vạch cạnh nhau, con dốc lên thêm 1/10. Giả sử tại cả chín vạch, cầu thang và con dốc chênh nhau không quá $m$. Ở giữa hai vạch, cầu thang không thấp hơn lúc ở vạch dưới, cũng không cao hơn lúc ở vạch trên. Cầu thang bị kẹp ở đó, nên không thể cách con dốc quá $m+\frac1{10}$. Ở chân và ở đỉnh, cả hai lối cùng bằng 0 và cùng bằng 1, nên hai đầu ấy cũng dùng được như hai vạch.

![Hình 5. Giữa hai vạch phấn, cầu thang bị nhốt trong một chiếc hộp. So với đoạn dốc, hộp chỉ cao thêm nhiều nhất m ở trên và nhiều nhất m ở dưới.](figs/05-vi.svg)

Với chín chỗ thì có thể đợi cho đến khi chỗ chậm nhất cũng xong, nên $m$ nhỏ bao nhiêu tùy ý. Ai còn chê 1/10 là nhiều thì cứ vạch 99 vạch để được 1/100. Vậy là: nếu giới hạn không nhảy ở đâu cả thì không chỉ từng độ chênh tiến tới 0, mà cả **độ chênh lớn nhất** cũng tiến tới 0. Đây là một định lý của George Pólya, và con chuột đành phải ra khỏi tấm thảm.

Bây giờ thì đo được ngọn đồi. Gieo $n$ đồng xu, mặt ngửa ghi $+1$, mặt sấp ghi $-1$, cộng lại rồi chia cho $\sqrt n$. Đó là tổng chuẩn hóa ở truyện 11.1, vì mỗi con số như thế có trung bình 0 và độ lệch chuẩn 1. Cầu thang của tổng nằm cạnh con dốc của đường cong chuẩn.

![Hình 6. Cầu thang của 4, 16 và 64 đồng xu, cùng con dốc của đường cong chuẩn.](figs/06-vi.svg)

Đi hết các bậc thì thấy độ chênh lớn nhất nằm ở giữa. Tại đó, cầu thang nhảy lên một đoạn bằng xác suất của "số mặt ngửa bằng số mặt sấp". Bên trái và bên phải như nhau, nên con dốc cắt bậc này đúng ở nửa chiều cao, và độ chênh lớn nhất bằng một nửa bậc. Với 4 đồng xu, 6 trong 16 cách có đúng hai mặt ngửa, cũng như 6 đường dẫn tới ô 2 trên tấm bảng nhỏ của Alice. Bậc ấy cao $6/16=0{,}375$, và độ chênh là 0,1875.

| Số đồng xu | Xác suất số ngửa bằng số sấp | Độ chênh lớn nhất |
|---:|---:|---:|
| 4 | 0,3750 | 0,1875 |
| 16 | 0,1964 | 0,0982 |
| 64 | 0,0993 | 0,0497 |
| 256 | 0,0498 | 0,0249 |

Số đồng xu gấp bốn thì độ chênh còn khoảng một nửa. Ông quản chợ thở phào. Từ nay, chữ "gần như" trên bảng giá của ông có nghĩa là: có người nói được độ chênh lớn nhất bằng bao nhiêu.

## Qua chiếc kính lúp

Ông còn nhầm thêm một lần nữa, và nhiều người cũng nhầm như thế. Ông tưởng hai con số có phân phối gần giống nhau thì bản thân chúng cũng gần bằng nhau. Hãy gieo một trăm đồng xu rồi đếm số mặt ngửa, và đếm cả số mặt sấp. Hai số đếm có phân phối giống hệt nhau, nên độ chênh bằng 0 ở mọi chỗ. Vậy mà nếu có 60 mặt ngửa thì chỉ có 40 mặt sấp. Phân phối cho biết xác suất trải ra trên các con số thế nào, chứ không cho biết hôm nay con số nào sẽ tới.

Tất cả những điều này dùng để làm gì? Một phân phối gần với ngọn đồi, đem dời chỗ hay kéo giãn, vẫn gần với ngọn đồi, miễn là ngọn đồi cũng được dời và kéo giãn y như vậy. Vì thế ta có thể rời chiếc thước của truyện 11.1 để quay về với bánh thật. Số bánh trung bình cho mỗi người khách là tổng của $n$ lượt quay chia cho $n$, tức là

$$1+\frac{1{,}55}{\sqrt n}\cdot Z_n.$$

Với 100 khách, đó là một ngọn đồi nhỏ quanh số 1, độ lệch chuẩn 0,155. Với 10 000 khách, độ lệch chuẩn chỉ còn 0,0155. Ngọn đồi hẹp dần, và cầu thang của số trung bình tiến về một bậc duy nhất ở số 1, như cầu thang của thợ bánh. Đó là luật yếu của số lớn ở chương 10: trung bình rồi sẽ nằm yên. Nhưng nếu đặt lên số 1 một chiếc kính lúp phóng to $\sqrt n$ lần thì những sai số nhỏ không biến mất. Chúng có hình ngọn đồi.

![Hình 7. Số bánh trung bình của 25, 100 và 400 khách. Ở trên, theo tỉ lệ thật, hình co lại quanh số 1. Ở dưới, phóng to 5, 10 và 20 lần, hình giữ nguyên bề rộng và thành ngọn đồi.](figs/07-vi.svg)

## Con đường đã đi

![Hình 8. Đường đi từ hai chiếc đồng hồ tới độ chênh lớn nhất.](figs/08-vi.svg)

::: {.verse}
**Hai lối lên đồi**

| Dốc xe một nét êm đềm,
| Bậc thang cứ nhảy từng thềm một bên.
| Chớ so từng điểm hai bên,
| Hỏi xem tới đó làm nên mấy phần.
| Dốc mà chẳng nhảy một lần,
| Phấn ghi chín vạch, chẳng cần thêm chi.
| Thang lên, chẳng xuống lúc đi,
| Giữa hai vạch phấn lấy gì mà sai.
:::

Với 256 đồng xu, một chiếc máy đã cộng hết các cách. Tối đến, ông quản chợ trút ngăn kéo tiền ra bàn, và trên bàn là một nghìn đồng xu. Lần này bậc ở giữa cao bao nhiêu, và chỉ với một cây bút chì thì có tìm ra được không?

## Bí mật toán học

> **Hội tụ theo phân phối.** Đặt $F_n(x)=\mathbb P(X_n\le x)$ và $F(x)=\mathbb P(X\le x)$. Phân phối của $X_n$ hội tụ theo phân phối tới phân phối của $X$, viết là $X_n\xrightarrow{d}X$, nếu $F_n(x)\to F(x)$ tại mỗi số thực $x$ mà $F$ không nhảy.
>
> **Định lý Pólya.** Nếu $X_n\xrightarrow{d}X$ và $F$ không nhảy ở đâu cả thì độ chênh lớn nhất tiến tới 0:
>
> $$\sup_x|F_n(x)-F(x)|\to0.$$
>
> **Dời và kéo giãn.** Nếu $Z_n\xrightarrow{d}Z$, $a_n\to a>0$ và $b_n\to b$ thì $a_nZ_n+b_n\xrightarrow{d}aZ+b$.
>
> **Định lý giới hạn trung tâm, nói theo cách này:** $Z_n\xrightarrow{d}Z$, trong đó $Z$ có phân phối chuẩn với trung bình 0 và độ lệch chuẩn 1.

Cách đọc các ký hiệu: $X_n$ là số do chiếc đồng hồ $n$ vạch chỉ, hoặc giờ mở quầy của thợ bánh vào ngày thứ $n$, còn $F_n$ là cầu thang của số ấy. Chữ $d$ trên mũi tên lấy từ chữ "distribution", nghĩa là phân phối. Chữ ấy nhắc rằng chỉ các phân phối lại gần nhau, còn các con số thì không nhất thiết. Ký hiệu $\sup$ là độ cao nhỏ nhất mà không độ chênh nào vượt qua. Trong truyện, đó là "độ chênh lớn nhất". Quy tắc thứ ba nói rằng đổi thước đo thì không hại gì, kể cả khi chiếc thước còn thay đổi chút ít theo $n$. Quy tắc này ta tạm tin. Cách chứng minh cũng dùng mẹo của những vạch phấn: cầu thang bị kẹp giữa hai chỗ gần $x$ mà giới hạn không nhảy.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hỏi về "không quá x" | Cầu thang và con dốc nhìn từ tàu | So một phân phối trên từng điểm rời với một phân phối trơn |
| Bỏ qua chỗ giới hạn nhảy | Thợ bánh không bao giờ mở đúng chín giờ | Khỏi chê oan một giới hạn tốt |
| Độ chênh lớn nhất, định lý Pólya | Chín vạch phấn trên dốc | Có một con số cho chữ "gần như", đúng ở mọi chỗ |
| Phân phối gần nhau, con số thì chưa chắc | 60 mặt ngửa và 40 mặt sấp | Đừng hứa quá nhiều về hôm nay |
| Phóng to căn n lần | Chiếc kính lúp đặt lên số trung bình | Thấy những sai số mà luật số lớn che mất |

## Thử nghĩ xem

1. Một thợ bánh khác, vào ngày thứ $n$, mở quầy **trước** chín giờ $1/n$ giờ. Ở những thời điểm nào thì xác suất đã mở của người này tiến tới xác suất của người đúng giờ? Lúc chín giờ có còn là chỗ khó không?
2. Một chiếc đồng hồ có 12 vạch. Cầu thang của chiếc đồng hồ ấy cách con dốc nhiều nhất bao nhiêu?
3. Có người nói: "Các con số trên bảng có phân phối gần với phân phối chuẩn, vậy con số nào cũng gần 0." Con lừa sẽ đáp thế nào?

::: {.answers}
**Lời giải.** 1. Ở mọi thời điểm. Lúc chín giờ, ngày nào người này cũng đã mở, nên câu trả lời là "rồi", giống như người đúng giờ. Chỗ nhảy của giới hạn cũng có khi vô hại, nhưng ta không thể trông vào điều đó. 2. Nhiều nhất một bậc, tức 1/12. 3. Rằng phân phối cho biết các con số nằm tản ra thế nào, chứ không cho biết từng con số nằm ở đâu. Trong 100 con số như thế, khoảng 32 số cách 0 hơn 1, như bảng ở truyện 11.1 cho thấy.
:::

## Ghi chú lịch sử

**Ai gọi định lý này là trung tâm?** Năm 1920, George Pólya viết một bài báo bằng tiếng Đức về "zentraler Grenzwertsatz" của phép tính xác suất, đăng trên tạp chí Mathematische Zeitschrift, tập 8. Danh mục những lần dùng đầu tiên của các từ toán học do Jeff Miller lập nói rằng có lẽ chính ông đặt ra cái tên ấy trong bài này. Chữ "trung tâm" không chỉ phần giữa của đường cong. Chữ ấy muốn nói định lý giữ vị trí trung tâm trong lý thuyết. Ở tiếng Anh, danh mục tìm thấy "central limit theorem" vào năm 1937, trong một cuốn sách của Harald Cramér.

*Nguồn: J. Miller, Earliest Known Uses of Some of the Words of Mathematics (C), MacTutor, Đại học St Andrews.*

**Ba lần "chuẩn".** Cũng bộ danh mục ấy cho biết tên gọi "normal" của đường cong đã được ba người dùng độc lập với nhau: Charles Peirce năm 1873, Wilhelm Lexis năm 1877 và Francis Galton năm 1877.

*Nguồn: J. Miller, Earliest Known Uses of Some of the Words of Mathematics (N), MacTutor, Đại học St Andrews.*
